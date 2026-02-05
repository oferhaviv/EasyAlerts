from dataclasses import dataclass

from domain.ports.alerts_repository import AlertsRepository
from domain.ports.market_data_provider import MarketDataProvider
from domain.ports.notifier import Notifier

from infrastructure.alerts_repo.in_memory_repo import InMemoryAlertsRepository
from infrastructure.market_data.fake_market_data import FakeMarketDataProvider
from infrastructure.notifier.console_notifier import ConsoleNotifier


@dataclass(frozen=True)
class Container:
    alerts_repo: AlertsRepository
    market_data: MarketDataProvider
    notifier: Notifier


def build_container() -> Container:
    return Container(
        alerts_repo=InMemoryAlertsRepository(),
        market_data=FakeMarketDataProvider(),
        notifier=ConsoleNotifier(),
    )
