from twilio.rest import Client
from configs.config import settings

class OTPService:
    def __init__(self):
        self.client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

    def send_otp(self, phone: str, otp: str):
        try:
            message = self.client.messages.create(
                body=f"Your OTP is {otp}",
                from_=settings.TWILIO_PHONE,
                to=phone
            )
            return message.sid
        except Exception as e:
            raise RuntimeError(f"Failed to send OTP: {str(e)}")
