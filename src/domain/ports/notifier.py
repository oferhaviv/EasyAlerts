from abc import ABC, abstractmethod
from application.dtos.events import SendMessageRequested


class Notifier(ABC):
    @abstractmethod
    async def notify(self, msg: SendMessageRequested) -> None: ...
