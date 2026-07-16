from app.models.alert import SecurityAlert
from app.services.alert_normalizer import AlertNormalizer
from app.services.mitre_mapper import MitreMapper
from app.services.risk_scorer import RiskScorer
from app.services.mock_ai_analyzer import MockAIAnalyzer


class AnalysisEngine:
    def __init__(self):
        self.normalizer = AlertNormalizer()
        self.mitre_mapper = MitreMapper()
        self.risk_scorer = RiskScorer()
        self.ai_analyzer = MockAIAnalyzer()

    def analyze(self, alert: SecurityAlert):
        normalized_alert = self.normalizer.normalize(alert)

        mitre_mapping = self.mitre_mapper.map_event(
            normalized_alert["event_id"]
        )

        risk = self.risk_scorer.calculate(
            normalized_alert["severity"]
        )

        ai_analysis = self.ai_analyzer.analyze(
            normalized_alert,
            mitre_mapping,
            risk
        )

        return {
            "status": "completed",
            "alert": normalized_alert,
            "mitre": mitre_mapping,
            "risk": risk,
            "analysis": ai_analysis
        }