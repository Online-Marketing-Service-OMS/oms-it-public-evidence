"""Illustrative evidence gate; no network, secrets or production dependencies."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Evidence:
    source: str
    verified: bool
    claim: str

def answer(claim: str, evidence: list[Evidence]) -> dict:
    """Only return a supported claim when a matching verified record exists."""
    matches = sorted({e.source.strip() for e in evidence
                      if e.verified is True and e.claim == claim and e.source.strip()})
    if not claim.strip() or not matches:
        return {"status": "unverified", "claim": None, "sources": []}
    return {"status": "supported", "claim": claim, "sources": matches}
