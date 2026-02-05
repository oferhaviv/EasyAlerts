from abc import ABC, abstractmethod
from domain.models.quote import Quote


class MarketDataProvider(ABC):
    @abstractmethod
    async def get_quote(self, symbol: str) -> Quote: ...
