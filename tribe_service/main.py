"""
Flicker — TRIBE v2 inference service

Usage:
    uvicorn tribe_service.main:app --host 0.0.0.0 --port 8000
    # or from project root:
    python -m uvicorn tribe_service.main:app --port 8000
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pathlib import Path

from .model import run_inference
from .roi_masker import extract_all_rois

app = FastAPI(title="Flicker / TRIBE v2 service")


class PredictRequest(BaseModel):
    path: str


class PredictResponse(BaseModel):
    roi_activations: dict[str, float]
    n_seconds: int


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    path = Path(req.path)

    if not path.exists():
        raise HTTPException(status_code=404, detail=f"File not found: {req.path}")

    try:
        cortical, subcortical, n_seconds = run_inference(str(path))
        roi_activations = extract_all_rois(cortical, subcortical)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference failed: {e}")

    return PredictResponse(roi_activations=roi_activations, n_seconds=n_seconds)
