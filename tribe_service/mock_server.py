"""
Mock TRIBE v2 service for testing the full pipeline without the real model.

Returns synthetic ROI activations based on the input file.
Uses deterministic noise seeded by filename so results are reproducible.

Usage:
    python -m tribe_service.mock_server
    # or
    uvicorn tribe_service.mock_server:app --port 8000
"""

import hashlib
import random
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Flicker — Mock TRIBE v2 service")

# All ROIs the real service would return
ALL_ROIS = [
    # Subcortical
    "nucleus_accumbens",
    "vta_sn",
    "ventral_pallidum",
    "amygdala",
    # Cortical — reward
    "ofc_medial",
    "vmpfc",
    # Cortical — craving
    "insula_anterior",
    "acc_dorsal",
    "mpfc_dmn",
    "dlpfc",
    # Cortical — social
    "ffa_fusiform",
    "tpj",
]

# Preset profiles for different content archetypes.
# Values are mean activations (arbitrary units, z-scored later by score_engine).
PROFILES = {
    "viral":    {"nucleus_accumbens": 2.1, "vta_sn": 1.9, "insula_anterior": 1.7,
                 "ffa_fusiform": 1.8, "amygdala": 1.5, "ofc_medial": 0.8,
                 "vmpfc": 0.6, "acc_dorsal": 1.6, "mpfc_dmn": 1.4,
                 "dlpfc": 0.4, "ventral_pallidum": 0.7, "tpj": 1.3},
    "satisfying": {"nucleus_accumbens": 1.4, "vta_sn": 1.1, "insula_anterior": 0.9,
                   "ffa_fusiform": 0.7, "amygdala": 0.8, "ofc_medial": 1.6,
                   "vmpfc": 1.5, "acc_dorsal": 0.6, "mpfc_dmn": 0.8,
                   "dlpfc": 1.2, "ventral_pallidum": 1.4, "tpj": 0.5},
    "boring":   {"nucleus_accumbens": 0.3, "vta_sn": 0.2, "insula_anterior": 0.3,
                 "ffa_fusiform": 0.2, "amygdala": 0.2, "ofc_medial": 0.3,
                 "vmpfc": 0.3, "acc_dorsal": 0.2, "mpfc_dmn": 0.3,
                 "dlpfc": 0.8, "ventral_pallidum": 0.3, "tpj": 0.2},
}


def _profile_from_filename(name: str) -> str:
    """Pick a profile based on filename keywords."""
    lower = name.lower()
    if any(k in lower for k in ("viral", "tiktok", "reel", "short", "meme", "cat", "fail")):
        return "viral"
    if any(k in lower for k in ("satisfying", "asmr", "calm", "relax", "nature", "art")):
        return "satisfying"
    return "boring"


def _synthetic_activations(file_path: str) -> dict[str, float]:
    """Generate deterministic synthetic ROI activations from file path."""
    name = Path(file_path).name
    seed = int(hashlib.md5(name.encode()).hexdigest(), 16) % (2**31)
    rng = random.Random(seed)

    profile_key = _profile_from_filename(name)
    profile = PROFILES[profile_key]

    # Add per-file noise (±20%)
    return {
        roi: round(profile.get(roi, 0.5) * rng.uniform(0.8, 1.2), 4)
        for roi in ALL_ROIS
    }


class PredictRequest(BaseModel):
    path: str


class PredictResponse(BaseModel):
    roi_activations: dict[str, float]
    n_seconds: int


@app.get("/health")
def health():
    return {"status": "ok", "mode": "mock"}


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    path = Path(req.path)
    if not path.exists():
        raise HTTPException(status_code=404, detail=f"File not found: {req.path}")

    activations = _synthetic_activations(req.path)
    profile = _profile_from_filename(path.name)
    print(f"  [mock] {path.name} → profile={profile}")

    return PredictResponse(roi_activations=activations, n_seconds=30)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
