from twilio.rest import Client
from components.notifications.interfaces import NotificationSender
from configs.config import settings


class TwilioSMSSender(NotificationSender):
    def __init__(self):
        self.client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        self.from_number = settings.TWILIO_PHONE
        self.msg_service_id =settings.TWILIO_MSG_SERVICE_ID

    async def send(self, **kwargs) -> bool:
        recipient = kwargs.get("recipient")
        message = kwargs.get("message")

        try:
            res = self.client.messages.create(
                body=message,
                messaging_service_sid=self.msg_service_id,
                to=recipient
            )
            print(res.sid)
            return bool(res.sid)
        except Exception as e:
            print(f"Twilio SMS send failed: {e}")
            return False
