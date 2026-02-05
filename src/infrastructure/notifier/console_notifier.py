from domain.ports.notifier import Notifier
from application.dtos.events import SendMessageRequested


class ConsoleNotifier(Notifier):
    async def notify(self, msg: SendMessageRequested) -> None:
        # MVP: במקום Pub/Sub + Telegram send, רק מדפיס
        print(f"[NOTIFY] channel={msg.channel} user={msg.user_id} template={msg.template} params={msg.params}")
