from datetime import datetime
from uuid import uuid4

from application.dtos.events import SendMessageRequested
from domain.engine.alert_engine import should_trigger
from domain.models.enums import AlertStatus
from domain.ports.alerts_repository import AlertsRepository
from domain.ports.market_data_provider import MarketDataProvider
from domain.ports.notifier import Notifier


async def poll_and_evaluate(
    repo: AlertsRepository,
    mdp: MarketDataProvider,
    notifier: Notifier,
    *,
    symbols: list[str],
) -> dict:
    checked = 0
    triggered = 0

    for symbol in symbols:
        checked += 1
        quote = await mdp.get_quote(symbol)
        alerts = await repo.list_open_by_symbol(symbol.upper())

        for alert in alerts:
            if not should_trigger(alert, quote):
                continue

            triggered += 1
            alert.status = AlertStatus.TRIGGERED
            alert.triggered_at = datetime.utcnow()
            await repo.update(alert)

            await notifier.notify(
                SendMessageRequested(
                    notification_id=str(uuid4()),
                    channel=alert.channel,
                    user_id=alert.user_id,
                    template="ALERT_TRIGGERED",
                    params={
                        "alert_id": alert.id,
                        "symbol": alert.symbol,
                        "direction": alert.direction.value,
                        "threshold": alert.threshold,
                        "price": quote.price,
                    },
                    occurred_at=datetime.utcnow(),
                )
            )

    return {"checked": checked, "triggered": triggered}
