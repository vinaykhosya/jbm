from beanie import PydanticObjectId
from typing import Optional, List
from components.users.model import User
from core.exception_handler import CustomException
from pydantic import EmailStr


class UserDAL:
    async def add(self, user: User) -> User:
        try:
            user.get_password_hash()
            return await user.insert()
        except Exception as ex:
            raise CustomException(ex)

    async def get_all(self, page: int = 0, limit: int = 10) -> tuple[list[User], int]:
        try:
            cursor = User.find().skip(page).limit(limit)
            users = await cursor.to_list()
            total = await User.count()
            return users, total
        except Exception as ex:
            raise CustomException(ex)

    async def get_by_id(self, user_id: PydanticObjectId) -> Optional[User]:
        try:
            return await User.get(user_id)
        except Exception as ex:
            raise CustomException(ex)

    async def get_by_email(self, email: EmailStr) -> Optional[User]:
        try:
            return await User.find_one(User.email == email)
        except Exception as ex:
            raise CustomException(ex)

    async def update(self, user_id: PydanticObjectId, data: dict) -> Optional[User]:
        try:
            user = await User.get(user_id)
            if not user:
                return None

            for key, value in data.items():
                setattr(user, key, value)
            user.updated_at = user.updated_at.now()
            await user.save()
            return user
        except Exception as ex:
            raise CustomException(ex)

    async def delete(self, user_id: PydanticObjectId) -> bool:
        try:
            user = await User.get(user_id)
            if not user:
                return False
            await user.delete()
            return True
        except Exception as ex:
            raise CustomException(ex)

    
    
    async def get_by_phone(self, phone_number: str) -> Optional[User]:
        return await User.find_one(User.phone_number == phone_number)
    async def get_or_create_by_phone(self, phone_number: str) -> User:
        user = await self.get_by_phone(phone_number)
        if user:
            return user
        
        user = User(
            phone_number=phone_number,
            auth_method="twilio",
            is_active=True,
            is_verfied=True,
        )
        await user.insert()
        return user