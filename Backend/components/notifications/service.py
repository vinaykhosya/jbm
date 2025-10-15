from components.notifications.factory import NotifierFactory
from typing import Any
class NotificationService:
    
    def __init__(self):
        pass
    async def notify(self,**kwargs:Any):
        channels =kwargs.get('channels')
        for channel in channels:
            notifier = NotifierFactory.get_notifier(channel)
            await notifier.send(**kwargs)


    async def stream (Self):
        pass