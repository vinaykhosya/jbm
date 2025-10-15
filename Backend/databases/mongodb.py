
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from components.users.model import User
from components.inventory_master.model import Inventory
from configs.config import settings
from typing import Optional


class MongoDB:
    def __init__(self, uri: str, db_name: str):
        self._uri = uri
        self._db_name = db_name
        self._client: Optional[AsyncIOMotorClient] = None

    async def init(self):
        self._client = AsyncIOMotorClient(self._uri)
        await init_beanie(
            database=self._client[self._db_name],
            document_models=[User, Inventory]
        )

    def get_client(self) -> AsyncIOMotorClient:
        if self._client is None:
            raise RuntimeError("MongoDB not initialized. Call `init()` first.")
        return self._client
    
    def close(self):
        if self._client:
            self._client.close()
            self._client = None
