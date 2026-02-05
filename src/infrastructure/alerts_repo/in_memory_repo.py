from domain.models.alert import Alert
from domain.models.enums import AlertStatus
from domain.ports.alerts_repository import AlertsRepository


class InMemoryAlertsRepository(AlertsRepository):
    def __init__(self) -> None:
        self._alerts: dict[str, Alert] = {}

    async def create(self, alert: Alert) -> Alert:
        self._alerts[alert.id] = alert
        return alert

    async def get_by_id(self, alert_id: str) -> Alert | None:
        return self._alerts.get(alert_id)

    async def list_open_by_user(self, user_id: str) -> list[Alert]:
        return [a for a in self._alerts.values() if a.user_id == user_id and a.status == AlertStatus.OPEN]

    async def list_open_by_symbol(self, symbol: str) -> list[Alert]:
        s = symbol.upper()
        return [a for a in self._alerts.values() if a.symbol == s and a.status == AlertStatus.OPEN]

    async def update(self, alert: Alert) -> None:
        self._alerts[alert.id] = alert
