from typing import Optional

from beanie import PydanticObjectId

from components.inventory_master.dal import InventoryDAL
from components.inventory_master.model import AddInventoryRequest, InventoryDetailedResponse, UpdateInventoryRequest
from components.inventory_master.model import Inventory


class InventoryService:

    def __init__(self, inventory_dal: InventoryDAL):
        self.inventory_dal = inventory_dal

    async def create_document(self, data: AddInventoryRequest) -> InventoryDetailedResponse:
        valid_data = Inventory.model_validate(data)
        document = await self.inventory_dal.add(valid_data)
        return InventoryDetailedResponse(**document.model_dump()) if document else None

    async def get_document(self, uid: PydanticObjectId) -> Optional[InventoryDetailedResponse]:
        document = await self.inventory_dal.get_by_id(uid)
        return InventoryDetailedResponse(**document.model_dump()) if document else None

    async def get_documents_paginated(self, page: int = 1, limit: int = 10) -> tuple[list[InventoryDetailedResponse], int, int]:
        page = (page - 1) * limit
        documents, fetched_records, total_records = await self.inventory_dal.get_all_paginated(page=page, limit=limit)
        return [InventoryDetailedResponse(**document.model_dump()) for document in documents], fetched_records, total_records

    async def get_dropdown_documents(self) -> tuple[list[InventoryDetailedResponse], int]:
        documents, total_records = await self.inventory_dal.get_all()
        return [InventoryDetailedResponse(**document.model_dump()) for document in documents], total_records

    async def update_document(self, uid: PydanticObjectId, update_data: UpdateInventoryRequest) -> Optional[
        InventoryDetailedResponse]:
        update_model_dump = update_data.model_dump(exclude_unset=True)
        updated_document = await self.inventory_dal.update_by_id(uid, update_model_dump)
        return InventoryDetailedResponse(**updated_document.model_dump()) if updated_document else None

    async def delete_document(self, uid: PydanticObjectId) -> bool:
        return await self.inventory_dal.delete_by_id(uid)
