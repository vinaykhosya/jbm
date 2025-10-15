from fastapi import APIRouter, Depends, status,Security
from dependency_injector.wiring import inject, Provide
from core.authentication import auth_scheme
from components.users.service import UserService
from components.users.model import (
    AddUserRequest,
    UpdateUserRequest,UserDetailsResponse
)
from fastapi.responses import JSONResponse
from core.exception_handler import CustomException
from core.container import Container
from utils.response import response_model






protected_router = APIRouter(dependencies=[Security(auth_scheme)])
user_router =APIRouter()

@user_router.post("/", status_code=status.HTTP_201_CREATED)
@inject
async def create_user(
    data: AddUserRequest,
    user_service: UserService = Depends(Provide[Container.user_service])
):
    try:
        res_user = await user_service.create_user(data)
        if not res_user:
            return response_model([], "No users found", status="failed")
        return response_model(
            data=res_user,
            message="Users Updated successfully",
            status="success",
        )
    except Exception as ex:
        raise CustomException(ex)   




@user_router.get("/", status_code=status.HTTP_200_OK)
@inject
async def get_all_users(
    page: int = 0,
    limit: int = 10,
    user_service: UserService = Depends(Provide[Container.user_service])
):
    try:
        res_users, total = await user_service.list_users(page=page, limit=limit)
        if not res_users:
            return response_model([], "No users found", status="failed")
        return response_model(
            data=res_users,
            message="Users fetched successfully",
            status="success",
            meta={"total": total, "page": page, "limit": limit}
        )
    except Exception as ex:
        raise CustomException(ex)    

@user_router.get("/{user_id}", status_code=status.HTTP_200_OK)
@inject
async def get_user_by_id(
    user_id: str,
    user_service: UserService = Depends(Provide[Container.user_service])
):
    try:
        res_user= await user_service.get_user(user_id)
        if not res_user:
            return response_model([], "No users found", status="failed")
        return response_model(
            data=res_user,
            message="Users fetched successfully",
            status="success",
        )
    
    except Exception as ex:
        raise CustomException(ex)    


@user_router.put("/{user_id}", status_code=status.HTTP_200_OK)
@inject
async def update_user(
    user_id: str,
    data: UpdateUserRequest,
    user_service: UserService = Depends(Provide[Container.user_service])
):
    try:
        
        res_user = await user_service.update_user(user_id, data)
        if not res_user:
            return response_model([], "No users found", status="failed")
        return response_model(
            data=res_user,
            message="Users Updated successfully",
            status="success",
        )
    except Exception as ex:
        raise CustomException(ex)    



@user_router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
@inject
async def delete_user(
    user_id: str,
    user_service: UserService = Depends(Provide[Container.user_service])
):
    try:
        res_user =await user_service.delete_user(user_id)
        if not res_user:
            return response_model([], "No users found", status="failed")
        return response_model(
            data=res_user,
            message="Users Updated successfully",
            status="success",
        )
    except Exception as ex:
        raise CustomException(ex)    