from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any, List
import os

app = FastAPI(title="Ideology Audit - API")

class AuditRequest(BaseModel):
    tenant_id: str
    text: str
    metadata: Dict[str, Any] = {}

class AuditResult(BaseModel):
    flagged: bool
    reasons: List[str]
    confidence: float


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/v1/audit", response_model=AuditResult)
async def audit(req: AuditRequest):
    # Simple rule-based placeholder; replace with rules + ML pipeline
    keywords = os.getenv("RULE_KEYWORDS", "forbidden,banned").split(",")
    text = (req.text or "").lower()
    reasons = []
    for kw in keywords:
        k = kw.strip().lower()
        if k and k in text:
            reasons.append(f"matched_keyword:{k}")
    flagged = len(reasons) > 0
    confidence = 0.95 if flagged else 0.02
    return AuditResult(flagged=flagged, reasons=reasons, confidence=confidence)
