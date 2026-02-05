from domain.models.alert import Alert
from domain.models.quote import Quote
from domain.models.enums import AlertStatus, Direction


def should_trigger(alert: Alert, quote: Quote) -> bool:
    if alert.status != AlertStatus.OPEN:
        return False

    if alert.direction == Direction.ABOVE:
        return quote.price >= alert.threshold
    return quote.price <= alert.threshold
