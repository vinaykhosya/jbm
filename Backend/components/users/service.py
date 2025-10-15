from components.users.model import AddUserRequest, UpdateUserRequest,UserDetailsResponse
from components.users.dal import UserDAL
from components.users.model import User
# from core.security import create_access_token
# from core.exception_handler import CustomException
from typing import List, Optional
from beanie import PydanticObjectId
from components.media.service import MinioUploader
import uuid

class UserService:
    def __init__(self,user_dal :UserDAL,media_upload :MinioUploader):
        self.user_dal = user_dal
        self.media_upload =media_upload
    async def create_user(self, user_data: AddUserRequest) -> UserDetailsResponse:
        name_parts = filter(None, [user_data.first_name, user_data.last_name])
        file_name = "-".join(name_parts) or str(uuid.uuid4())
        if user_data.profile_picture:
            object_path = await self.media_upload.upload_from_base64(filename=file_name,file=user_data.profile_picture, folder_path="/profile_pictures")
            user_data.profile_picture = object_path
        valid_user = User.model_validate(user_data)   
        user_doc = await self.user_dal.add(valid_user)
        return UserDetailsResponse(**user_doc.model_dump()) if user_doc else None

    async def list_users(self, page: int = 0, limit: int = 10) -> tuple[list[UserDetailsResponse], int]:
        page =(page - 1) * limit
        users, total = await self.user_dal.get_all(page=page, limit=limit)
        return [UserDetailsResponse(**user.model_dump()) for user in users], total


    async def get_user(self, user_id: PydanticObjectId) -> Optional[UserDetailsResponse]:
        user = await self.user_dal.get_by_id(user_id)
        return UserDetailsResponse(**user.model_dump()) if user else None

    async def update_user(self, user_id: PydanticObjectId, update_data: UpdateUserRequest) -> Optional[UserDetailsResponse]:
        update_model_dump = update_data.model_dump(exclude_unset=True)
        if "password" in update_model_dump:
            dummy = User(password=update_model_dump["password"])
            dummy.get_password_hash()
            update_model_dump["password"] = dummy.password
        user = await self.user_dal.get_by_id(user_id)
        
        name_parts = filter(None, [user.first_name, user.last_name])
        file_name = "-".join(name_parts) or str(uuid.uuid4())
        if update_data.profile_picture:
            object_path = await self.media_upload.upload_from_base64(filename=file_name,file =update_data.profile_picture, folder_path="/profile_pictures")
            update_model_dump["profile_picture"] = object_path
        
        user = await self.user_dal.update(user_id, update_model_dump)
        return UserDetailsResponse(**user.model_dump()) if user else None

    async def delete_user(self, user_id: PydanticObjectId) -> bool:
        return await self.user_dal.delete(user_id)
