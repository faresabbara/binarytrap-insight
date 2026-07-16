from pydantic import BaseModel


class AIAnalysis(BaseModel):
    executive_summary: str
    what_happened: str
    why_it_matters: str
    evidence_observed: list[str]
    mitre_explanation: str
    investigation_steps: list[str]
    recommended_containment: list[str]
    false_positive_considerations: list[str]