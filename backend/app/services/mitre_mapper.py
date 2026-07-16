class MitreMapper:

    def map_event(self, event_id: str):

        mappings = {
            "4625": {
                "tactic": "Credential Access",
                "technique_id": "T1110",
                "technique": "Brute Force"
            },

            "4624": {
                "tactic": "Initial Access",
                "technique_id": "T1078",
                "technique": "Valid Accounts"
            }
        }

        return mappings.get(
            event_id,
            {
                "tactic": "Unknown",
                "technique_id": "Unknown",
                "technique": "Unknown"
            }
        )