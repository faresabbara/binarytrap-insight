class RiskScorer:

    def calculate(self, rule_level: int):
        if rule_level >= 13:
            return {
                "severity": "Critical",
                "score": 90
            }

        if rule_level >= 10:
            return {
                "severity": "High",
                "score": 75
            }

        if rule_level >= 7:
            return {
                "severity": "Medium",
                "score": 50
            }

        return {
            "severity": "Low",
            "score": 25
        }