from dataclasses import dataclass
from datetime import datetime


@dataclass
class Quote:
    symbol: str
    price: float
    timestamp: datetime
