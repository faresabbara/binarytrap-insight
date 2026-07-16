from app.models.analysis import AIAnalysis


class MockAIAnalyzer:
    def analyze(
        self,
        alert: dict,
        mitre_mapping: dict,
        risk: dict
    ) -> AIAnalysis:
        return AIAnalysis(
            executive_summary=(
                f"A {risk['severity'].lower()}-severity security alert was detected "
                f"on {alert['destination_host']} involving the account "
                f"{alert['target_user']}."
            ),
            what_happened=(
                f"The system recorded event ID {alert['event_id']}: "
                f"{alert['description']}. The activity originated from "
                f"{alert['source_ip']}."
            ),
            why_it_matters=(
                "Repeated or unauthorized authentication failures may indicate "
                "credential guessing, brute-force activity, or an incorrectly "
                "configured service."
            ),
            evidence_observed=[
                f"Source IP: {alert['source_ip']}",
                f"Destination host: {alert['destination_host']}",
                f"Target account: {alert['target_user']}",
                f"Event ID: {alert['event_id']}",
                f"Wazuh rule level: {alert['severity']}"
            ],
            mitre_explanation=(
                f"This alert is mapped to {mitre_mapping['technique_id']} "
                f"({mitre_mapping['technique']}) under the "
                f"{mitre_mapping['tactic']} tactic."
            ),
            investigation_steps=[
                "Check how many failed logins came from the same source IP.",
                "Determine whether other user accounts were targeted.",
                "Check whether a successful login occurred after the failures.",
                "Confirm whether the source IP belongs to an authorized system."
            ],
            recommended_containment=[
                "Temporarily block the source IP if it is unauthorized.",
                "Review the targeted account for suspicious activity.",
                "Reset the account password if compromise is suspected."
            ],
            false_positive_considerations=[
                "The user may have entered an incorrect password.",
                "A service may be using outdated stored credentials.",
                "The source IP may belong to an approved testing system."
            ]
        )