from abc import ABC, abstractmethod
from domain.models.alert import Alert


class AlertsRepository(ABC):
    @abstractmethod
    async def create(self, alert: Alert) -> Alert: ...

    @abstractmethod
    async def get_by_id(self, alert_id: str) -> Alert | None: ...

    @abstractmethod
    async def list_open_by_user(self, user_id: str) -> list[Alert]: ...

    @abstractmethod
    async def list_open_by_symbol(self, symbol: str) -> list[Alert]: ...

    @abstractmethod
    async def update(self, alert: Alert) -> None: ...
