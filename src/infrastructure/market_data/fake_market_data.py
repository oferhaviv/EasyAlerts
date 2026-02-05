import random
from datetime import datetime

from domain.models.quote import Quote
from domain.ports.market_data_provider import MarketDataProvider


class FakeMarketDataProvider(MarketDataProvider):
    async def get_quote(self, symbol: str) -> Quote:
        price = round(random.uniform(150, 550), 2)
        return Quote(symbol=symbol.upper(), price=price, timestamp=datetime.utcnow())
