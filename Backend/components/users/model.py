from beanie import Document,PydanticObjectId
from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime,timezone
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"])


class User(Document):
    email: Optional[EmailStr]=None
    password: Optional[str]=None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: Optional[str] = None
    auth_method :Optional[str] = None
    is_active: Optional[bool] = None
    phone_number: Optional[str] = None
    profile_picture :Optional[str]=None
    is_verfied :Optional[bool] =False 
    created_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))


    def verify_password(self, plain_password: str) -> bool:
        return pwd_context.verify(plain_password, self.password)

    def get_password_hash(self):
        self.password = pwd_context.hash(self.password)

    class Settings:
        name = "users"

    class Config:
        from_attributes = True



class AddUserRequest(BaseModel):
    first_name: Optional[str] = None
    is_verfied :Optional[bool] =False 
    last_name: Optional[str] = None
    email: Optional[EmailStr]=None
    auth_method :Optional[str] = None
    profile_picture :Optional[str]=None
    phone_number: Optional[str] = None
    is_active: Optional[bool] = None
    role: Optional[str] = None
    password: Optional[str] =None

    class Config:
        from_attributes = True


class UpdateUserRequest(BaseModel):
    email: Optional[str] = None
    is_verfied :Optional[bool] =None
    phone_number: Optional[str] = None
    is_active: Optional[bool] = None
    auth_method :Optional[str] = None
    profile_picture :Optional[str]=None
    role: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    password: Optional[str] = None

    class Config:
        from_attributes = True




class UserDetailsResponse(BaseModel):
    id: Optional[PydanticObjectId] = None
    is_verfied: Optional[bool] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    auth_method: Optional[str] = None
    profile_picture: Optional[str] = None
    phone_number: Optional[str] = None
    is_active: Optional[bool] = None
    role: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


