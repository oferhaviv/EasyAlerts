from dataclasses import dataclass
from datetime import datetime
from domain.models.enums import AlertStatus, Channel, Direction


@dataclass
class Alert:
    id: str
    user_id: str
    channel: Channel
    symbol: str
    direction: Direction
    threshold: float
    status: AlertStatus
    created_at: datetime
    triggered_at: datetime | None = None
