from dataclasses import dataclass
from datetime import datetime
from domain.models.enums import Channel


@dataclass
class SendMessageRequested:
    notification_id: str
    channel: Channel
    user_id: str
    template: str
    params: dict
    occurred_at: datetime
