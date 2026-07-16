from fastapi import APIRouter

from app.models.alert import SecurityAlert
from app.services.analysis_engine import AnalysisEngine

router = APIRouter()
analysis_engine = AnalysisEngine()


@router.post("/analyze")
def analyze_alert(alert: SecurityAlert):
    return analysis_engine.analyze(alert)