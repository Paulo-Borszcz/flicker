"""
Wrapper around facebook/tribev2.

Handles:
- image input  → wraps in a 30s moviepy clip
- video input  → passes directly
- cortical inference  → preds: (n_segments, 20484) via model.predict()
- temporal aggregation → mean across time axis

Notes:
- Text modality (LLaMA 3.2-3B) is disabled — requires gated HF access.
  We use video + audio features only (V-JEPA2 + Wav2Vec-BERT 2.0).
- Subcortical predictions require a separately trained checkpoint
  (facebook/tribev2-subcortical). For now subcortical activations
  are approximated from cortical mean (see score_engine.py).
"""

from __future__ import annotations

import os
import tempfile
from pathlib import Path

import numpy as np

# Lazy-loaded to avoid import overhead at startup
_model = None
_cache_folder = Path(os.environ.get("TRIBE_CACHE", "./cache"))

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff"}
VIDEO_EXTENSIONS = {".mp4", ".avi", ".mkv", ".mov", ".webm"}


def _get_model():
    global _model
    if _model is None:
        from tribev2 import TribeModel
        print("Loading TRIBE v2 model... (first run downloads ~1 GB checkpoint)")
        # Skip text features (LLaMA 3.2-3B is gated on HuggingFace).
        # V-JEPA2 (video) + Wav2Vec-BERT 2.0 (audio) are sufficient for
        # strong cortical reward-circuit predictions.
        _model = TribeModel.from_pretrained(
            "facebook/tribev2",
            cache_folder=str(_cache_folder),
            device="cpu",
            config_update={
                # Skip text (LLaMA gated) — video + audio only
                "data.features_to_use": ["audio", "video"],
                # Force feature extractors to CPU to avoid OOM on consumer GPUs.
                # V-JEPA2 ViT-G is ~2GB; TRIBE brain model ~700MB.
                "data.video_feature.image.device": "cpu",
                "data.audio_feature.device": "cpu",
            },
        )
        print("Model loaded.")
    return _model


def _get_video_duration(video_path: Path) -> float:
    """Return video duration in seconds using ffprobe."""
    import subprocess, json
    result = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(video_path)],
        capture_output=True, text=True
    )
    info = json.loads(result.stdout)
    return float(info["format"]["duration"])


def _ensure_min_duration(video_path: Path, min_duration: float = 30.0) -> str:
    """Loop a video until it reaches min_duration. Returns path (new tmp or original)."""
    try:
        duration = _get_video_duration(video_path)
    except Exception:
        return str(video_path)

    if duration >= min_duration:
        return str(video_path)

    # Build ffmpeg filter to loop the video
    loops = int(min_duration / duration) + 1
    tmp = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
    import subprocess
    subprocess.run([
        "ffmpeg", "-y",
        "-stream_loop", str(loops),
        "-i", str(video_path),
        "-t", str(min_duration),
        "-c", "copy",
        tmp.name,
    ], capture_output=True, check=True)
    return tmp.name


def _wrap_image_as_video(image_path: Path, duration: float = 30.0) -> str:
    """Convert a static image to a 30s looped video file for TRIBE v2 input."""
    try:
        from moviepy import ImageClip  # moviepy v2+
    except ImportError:
        from moviepy.editor import ImageClip  # moviepy v1 fallback

    clip = ImageClip(str(image_path), duration=duration)
    tmp = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
    clip.write_videofile(
        tmp.name,
        fps=10,
        codec="libx264",
        audio=False,
        verbose=False,
        logger=None,
    )
    return tmp.name


def run_inference(file_path: str) -> tuple[np.ndarray, np.ndarray, int]:
    """
    Run TRIBE v2 cortical inference on a video or image file.

    Returns:
        cortical:    float32 array (20484,)  — mean activation per fsaverage5 vertex
        subcortical: float32 array (8802,)   — zeros (subcortical model not loaded)
        n_seconds:   int — number of predicted time segments
    """
    path = Path(file_path)
    suffix = path.suffix.lower()

    tmp_video = None

    if suffix in IMAGE_EXTENSIONS:
        tmp_video = _wrap_image_as_video(path)
        video_path = tmp_video
    elif suffix in VIDEO_EXTENSIONS:
        video_path = _ensure_min_duration(path)
        if video_path != str(path):
            tmp_video = video_path  # looped copy, clean up after
    else:
        raise ValueError(
            f"Unsupported file type: {suffix}. "
            f"Supported: {IMAGE_EXTENSIONS | VIDEO_EXTENSIONS}"
        )

    model = _get_model()

    try:
        df = model.get_events_dataframe(video_path=video_path)
        preds_cortical, _ = model.predict(events=df)
        # preds_cortical shape: (n_segments, 20484) on fsaverage5
        cortical_mean = preds_cortical.mean(axis=0).astype(np.float32)  # (20484,)
        n_seconds = preds_cortical.shape[0]

        # Subcortical: separately trained checkpoint not loaded here.
        subcortical_mean = np.zeros(8802, dtype=np.float32)

    finally:
        if tmp_video:
            os.unlink(tmp_video)

    return cortical_mean, subcortical_mean, n_seconds
