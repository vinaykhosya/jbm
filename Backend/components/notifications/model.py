from fastapi import APIRouter, Depends
from components.notifications.service import NotificationService
from pydantic import BaseModel


class NotificationRequest(BaseModel):
    channels: list[str]
    recipient: str
    message: str