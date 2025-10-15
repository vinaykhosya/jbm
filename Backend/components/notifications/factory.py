from typing import Type
from components.notifications.interfaces import NotificationSender
from components.notifications.strategies.email import SMTPSender
from components.notifications.strategies.sms import TwilioSMSSender
from components.notifications.strategies.web import WebNotifier


class NotifierFactory:
    strategies: dict[str, Type[NotificationSender]] = {
        "email": SMTPSender,
        "sms": TwilioSMSSender,
        "web": WebNotifier,
    }

    @classmethod
    def get_notifier(cls, channel: str) -> NotificationSender:
        strategy_cls = cls.strategies.get(channel)
        if not strategy_cls:
            raise ValueError(f"Unsupported notification channel: {channel}")
        return strategy_cls()
