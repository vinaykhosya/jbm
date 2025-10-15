from beanie import PydanticObjectId
from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, status
from fastapi.params import Depends

from components.inventory_master.model import AddInventoryRequest, UpdateInventoryRequest
from components.inventory_master.service import InventoryService
from core.container import Container
from core.exception_handler import CustomException
from utils.response import response_model

inventory_router = APIRouter()

@inventory_router.post(path="/", status_code=status.HTTP_201_CREATED)
@inject
async def create(data: AddInventoryRequest,
                 inventory_service: InventoryService = Depends(Provide[Container.inventory_service])):
    try:
        response = await inventory_service.create_document(data)
        if not response:
            return response_model(data=[],
                                  message="Creation Request Failed",
                                  status="failed")
        else:
            return response_model(
                data=response,
                message="Creation Request Completed Successfully",
                status="success",
            )
    except Exception as error:
        raise CustomException(error)

@inventory_router.get(path="/", status_code=status.HTTP_200_OK)
@inject
async def get_all_paginated(page: int = 1,
                            limit: int = 10,
                            inventory_service: InventoryService = Depends(Provide[Container.inventory_service])):
    try:
        meta_data = {
            "total_records": 0,
            "fetched_records":0,
            "page": page,
            "limit": limit
        }
        response, fetched_records, total_records = await inventory_service.get_documents_paginated(page=page, limit=limit)
        if not response:
            return response_model(data=[],
                                  message="No Record Found",
                                  status="failed",
                                  meta_data=meta_data)
        else:
            meta_data.update({"total_records": total_records})
            meta_data.update({"fetched_records": fetched_records})
            return response_model(
                data=response,
                message="Record Fetched Successfully",
                status="success",
                meta_data=meta_data
            )
    except Exception as error:
        raise CustomException(error)

@inventory_router.get("/dropdown/", status_code=status.HTTP_200_OK)
@inject
async def get_all_dropdown(inventory_service: InventoryService = Depends(Provide[Container.inventory_service])):
    try:
        meta_data = {
            "total_records": 0,
        }
        response, total_records = await inventory_service.get_dropdown_documents()
        if not response:
            return response_model(data=[],
                                  message="No Record Found",
                                  status="failed",
                                  meta_data=meta_data)
        else:
            meta_data.update({"total_records": total_records})
            return response_model(
                data=response,
                message="Record Fetched Successfully",
                status="success",
                meta_data=meta_data
            )
    except Exception as error:
        raise CustomException(error)

@inventory_router.get(path="/{uid}", status_code=status.HTTP_200_OK)
@inject
async def get_by_uid(uid:PydanticObjectId,
                     inventory_service: InventoryService = Depends(Provide[Container.inventory_service])):
    try:
        response = await inventory_service.get_document(uid)
        if not response:
            return response_model(data=[],
                                  message="No Record Found",
                                  status="failed")
        else:
            return response_model(
                data=response,
                message="Record Fetched Successfully",
                status="success"
            )
    except Exception as error:
        raise CustomException(error)

@inventory_router.put(path="/{uid}", status_code=status.HTTP_200_OK)
@inject
async def update_by_uid(uid:PydanticObjectId,
                        data: UpdateInventoryRequest,
                        inventory_service: InventoryService = Depends(Provide[Container.inventory_service])):
    try:
        response = await inventory_service.update_document(uid, data)
        if not response:
            return response_model(data=[],
                                  message="No Record Found",
                                  status="failed")
        else:
            return response_model(
                data=response,
                message="Record Updated Successfully",
                status="success"
            )
    except Exception as error:
        raise CustomException(error)

@inventory_router.delete(path="/{uid}", status_code=status.HTTP_200_OK)
@inject
async def delete_by_uid(uid:PydanticObjectId,
                     inventory_service: InventoryService = Depends(Provide[Container.inventory_service])):
    try:
        response = await inventory_service.delete_document(uid)
        if not response:
            return response_model(data=[],
                                  message="No Record Found",
                                  status="failed")
        else:
            return response_model(
                data=response,
                message="Record Deleted Successfully",
                status="success"
            )
    except Exception as error:
        raise CustomException(error)