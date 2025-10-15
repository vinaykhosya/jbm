from fastapi import APIRouter, dependencies,Depends,Request
from fastapi.responses import StreamingResponse
from components.notifications.service import NotificationService
from components.notifications.model import NotificationRequest
from utils.response import response_model
from core.exception_handler import CustomException
import asyncio,json,queue
from components.notifications.strategies.web import WebNotifier

notifier_router = APIRouter()


def get_notification_service() -> NotificationService:
    return NotificationService()

@notifier_router.post("/")
async def send_notification(payload: NotificationRequest,notification_service :NotificationService=Depends(get_notification_service)):
    try:
        res = await notification_service.notify(**payload.model_dump())
        if res:
                return response_model(message="Notification sent")
        return response_model(status="failed",message="Notification sending Failed")
    except Exception as e:
        raise CustomException(str(e))

@notifier_router.get("/stream/{event}")
async def stream_sse(event:str,request: Request):
    client_queue = queue.Queue(maxsize=10)
    WebNotifier.add_client(event, client_queue)

    async def event_stream():
        try:
            while True:
                if await request.is_disconnected():
                    break
                try:
                    data = client_queue.get(timeout=10)
                    yield f"data: {json.dumps(data)}\n\n"
                except queue.Empty:
                    await asyncio.sleep(1)
        finally:
            WebNotifier.remove_client(event, client_queue)

    return StreamingResponse(event_stream(), media_type="text/event-stream")


