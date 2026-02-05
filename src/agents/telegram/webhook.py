import re
from fastapi import APIRouter, Request

from config.di import Container
from domain.models.enums import Channel, Direction
from application.usecases.create_alert import create_alert
from json import JSONDecodeError
router = APIRouter()

# מאוד בסיסי: "AAPL מעל 500" או "AAPL יורדת 200"
PATTERN = re.compile(r"^\s*([A-Za-z.]{1,10})\s+(.+?)\s+(\d+(?:\.\d+)?)\s*$")


@router.post("/telegram/webhook")
async def telegram_webhook(request: Request):
    di: Container = request.app.state.di
    try:
        payload = await request.json()
    except JSONDecodeError:
        return {"ok": True, "error": "invalid_json"}

    text = payload.get("message", {}).get("text", "")
    chat_id = payload.get("message", {}).get("chat", {}).get("id")
    if not text or chat_id is None:
        return {"ok": True}

    m = PATTERN.match(text)
    if not m:
        return {"ok": True, "hint": "format: AAPL מעל 500 / AAPL יורדת 200"}

    symbol = m.group(1).upper()
    verb = m.group(2)
    threshold = float(m.group(3))

    direction = Direction.ABOVE if ("מעל" in verb or "פורצ" in verb) else Direction.BELOW

    alert = await create_alert(
        di.alerts_repo,
        user_id=str(chat_id),
        channel=Channel.telegram,
        symbol=symbol,
        direction=direction,
        threshold=threshold,
    )

    # MVP: לא שולחים לטלגרם עדיין; רק מחזירים OK
    return {"ok": True, "alertId": alert.id}
