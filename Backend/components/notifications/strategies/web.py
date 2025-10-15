from typing import Dict, List, Any
from queue import Queue, Full
import logging
from components.notifications.interfaces import NotificationSender

class WebNotifier(NotificationSender):
    # Map event → list of client queues
    clients: Dict[str, List[Queue]] = {}

    def __init__(self):
        pass

    async def send(self, **kwargs: Any) -> bool:
        try:
            event = kwargs.get("event")
            if not event:
                raise ValueError("Missing event name for web notification")
            self.broadcast(event, kwargs)
            return True
        except Exception as e:
            logging.error(f"WebNotifier send error: {e}")
            return False

    @classmethod
    def add_client(cls, event: str, client_queue: Queue):
        if event not in cls.clients:
            cls.clients[event] = []
        cls.clients[event].append(client_queue)
        logging.info(f"Client added for event '{event}'. Total: {len(cls.clients[event])}")

    @classmethod
    def remove_client(cls, event: str, client_queue: Queue):
        if event in cls.clients and client_queue in cls.clients[event]:
            cls.clients[event].remove(client_queue)
            logging.info(f"Client removed for event '{event}'.")

    @classmethod
    def broadcast(cls, event: str, data: dict):
        if event not in cls.clients:
            logging.info(f"No subscribers for event '{event}'")
            return
        for client in cls.clients[event]:
            try:
                client.put_nowait(data)
            except Full:
                logging.warning("Client queue full. Dropping data.")
