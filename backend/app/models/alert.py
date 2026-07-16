from pydantic import BaseModel


class SecurityAlert(BaseModel):
    rule_id: str
    rule_level: int
    description: str
    event_id: str
    source_ip: str
    destination_host: str
    target_user: str
    timestamp: str