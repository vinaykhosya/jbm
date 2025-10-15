from configs.config import settings
import smtplib
from email.mime.text import MIMEText
from components.notifications.interfaces import NotificationSender

class SMTPSender(NotificationSender):
    def __init__(self):
        self.host = settings.SMTP_SERVER
        self.port = settings.SMTP_PORT
        self.username = settings.SMTP_USER
        self.password = settings.SMTP_PASSWORD


    async def send(self, **kwargs) -> bool:
        
        recipient = kwargs.get("recipient")
        message = kwargs.get("message")
        subject = kwargs.get("subject", "Notification")
        try:
            msg = MIMEText(message)
            msg['Subject'] = subject
            msg['From'] = self.username
            msg['To'] = recipient

            with smtplib.SMTP(self.host, self.port) as server:
                server.starttls()
                server.login(self.username, self.password)
                server.sendmail(self.username, [recipient], msg.as_string())

            return True
        except Exception as e:
            print(f"SMTP send failed: {e}")
            return False

