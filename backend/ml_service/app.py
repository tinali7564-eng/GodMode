from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any, List
import random

app = FastAPI(title="ML Inference Service")

class InferRequest(BaseModel):
    tenant_id: str
    text: str
    metadata: Dict[str, Any] = {}

class InferResult(BaseModel):
    label: str
    confidence: float
    details: List[str] = []


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/v1/infer", response_model=InferResult)
async def infer(req: InferRequest):
    # Mock inference for MVP. Replace with real model/container later.
    txt = (req.text or "").lower()
    if "forbidden" in txt or "banned" in txt:
        return InferResult(label="flagged", confidence=0.95, details=["keyword_match"])
    # simple heuristic
    p = random.random()
    label = "safe" if p > 0.2 else "review"
    confidence = 0.6 + 0.4 * p
    return InferResult(label=label, confidence=confidence, details=[])
