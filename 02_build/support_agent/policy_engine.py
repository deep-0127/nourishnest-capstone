"""Deterministic policy guard that sits BEHIND the LLM: even if the model drifts, over-limit offers are blocked."""
from dataclasses import dataclass

HARD_STOP_TERMS = ["allergy","allergic","vomit","food poisoning","sick","ill after","hospital","foreign object","hair in",
                   "insect","cockroach","lawyer","legal","consumer court","police","influencer","followers","post this","viral","media"]
@dataclass
class Decision: action: str; priority: str; reason: str

def classify(message: str, requested_cash_inr: float = 0, is_b2b: bool = False, requests_data_right: bool = False,
             requested_credits: int = 0) -> Decision:
    m = message.lower()
    if any(t in m for t in HARD_STOP_TERMS):
        return Decision("ESCALATE","P1","safety/legal/public-reputation hard stop")
    if is_b2b: return Decision("ESCALATE","P2","B2B dispute")
    if requests_data_right: return Decision("ESCALATE","P2","data-subject request")
    if requested_cash_inr > 0 or requested_credits > 1: return Decision("ESCALATE","P2","exceeds agent policy limit")
    return Decision("RESOLVE","P3","within policy")
