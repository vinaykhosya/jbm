from typing import Optional

from beanie import PydanticObjectId

from components.inventory_master.model import Inventory
from core.exception_handler import CustomException


class InventoryDAL:
    async def add(self, data) -> Inventory:
        try:
            return await Inventory.insert(data)
        except Exception as error:
            raise CustomException(error)

    async def get_all_paginated(self, page: int = 1, limit: int = 10) -> tuple[list[Inventory], int, int]:
        try:
            cursor = Inventory.find().skip(page).limit(limit)
            inventory = await cursor.to_list()
            fetched_records = len(inventory)
            total_records = await Inventory.count()
            return inventory, fetched_records, total_records
        except Exception as error:
            raise CustomException(error)

    async def get_all(self) -> tuple[list[Inventory], int]:
        try:
            cursor = Inventory.find()
            inventory = await cursor.to_list()
            total = await Inventory.count()
            return inventory, total
        except Exception as error:
            raise CustomException(error)

    async def get_by_id(self, uid: PydanticObjectId) -> Optional[Inventory]:
        try:
            return await Inventory.get(uid)
        except Exception as error:
            raise CustomException(error)

    async def update_by_id(self, uid: PydanticObjectId, data: dict) -> Optional[Inventory]:
        try:
            inventory = await Inventory.get(uid)
            if not inventory:
                return None
            else:
                for key, value in data.items():
                    setattr(inventory, key, value)
                inventory.updated_at = inventory.updated_at.now()
                await Inventory.save(inventory)
                return inventory
        except Exception as error:
            raise CustomException(error)

    async def delete_by_id(self, uid: PydanticObjectId) -> bool:
        try:
            inventory = await Inventory.get(uid)
            if not inventory:
                return False
            else:
                await Inventory.delete(inventory)
                return True
        except Exception as error:
            raise CustomException(error)