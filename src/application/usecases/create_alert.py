from datetime import datetime
from uuid import uuid4

from domain.models.alert import Alert
from domain.models.enums import AlertStatus
from domain.ports.alerts_repository import AlertsRepository


async def create_alert(
    repo: AlertsRepository,
    *,
    user_id: str,
    channel,
    symbol: str,
    direction,
    threshold: float,
) -> Alert:
    alert = Alert(
        id=str(uuid4()),
        user_id=user_id,
        channel=channel,
        symbol=symbol.upper(),
        direction=direction,
        threshold=float(threshold),
        status=AlertStatus.OPEN,
        created_at=datetime.utcnow(),
    )
    return await repo.create(alert)
