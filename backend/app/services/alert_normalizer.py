from app.models.alert import SecurityAlert


class AlertNormalizer:

    def normalize(self, alert: SecurityAlert):
        return {
            "source": "wazuh",
            "rule_id": alert.rule_id,
            "event_id": alert.event_id,
            "severity": alert.rule_level,
            "description": alert.description,
            "source_ip": alert.source_ip,
            "destination_host": alert.destination_host,
            "target_user": alert.target_user,
            "timestamp": alert.timestamp
        }