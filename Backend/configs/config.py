from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal
from urllib.parse import quote_plus
from pathlib import Path
import os


class Settings(BaseSettings):
    env: Literal['local', 'staging', 'production'] = os.environ.get("env", "local")

    model_config = SettingsConfigDict(
        env_file=Path(f".{env}.env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # -- Database configuration --

    # MongoDB connection parts
    MONGO_USER: str=""
    MONGO_PASSWORD: str=''
    MONGO_SERVER: str  ='localhost'
    MONGO_PORT: int = 27017
    MONGO_DB: str ='testdb'
    MONGO_USE_SRV: bool = False

    # Cache
    REDIS_HOST: str = ""
    REDIS_PASSWORD: str = ""
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0

    # -- SMTP Server --
    SMTP_SENDER_EMAIL:str=""
    SMTP_USER:str=""
    SMTP_PASSWORD:str=""
    SMTP_PORT:str=""
    SMTP_SERVER:str=""

    # -- Twilio --
    TWILIO_ACCOUNT_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_PHONE: str = ""
    TWILIO_MSG_SERVICE_ID: str = ""
    TWILIO_VERIFY_SERVICE_ID: str = ""

    # 2 FACTOR
    FACTOR_BASE_URL:str=""
    FACTOR_API_KEY:str=""
    FACTOR_ENDPOINT:str=""
    FACTORY_TEMPLATE:str =""
    
    # SECRET KEY
    JWT_SECRET_KEY:str=""

    # -- URLS --
    MINIO_ENDPOINT:str=""
    MINIO_ACCESS_KEY:str=""
    MINIO_SECRET_KEY:str=""
    MINIO_SECURE :bool =False

    # Media
    MEDIA_BASE_URL:str = ""

    @property
    def mongo_database_uri(self) -> str:
        user = quote_plus(self.MONGO_USER)
        password = quote_plus(self.MONGO_PASSWORD)
        
        if self.env == "local":
            return f"mongodb://{user}:{password}@{self.MONGO_SERVER}:{self.MONGO_PORT}/{self.MONGO_DB}?authSource=admin"
        if self.MONGO_USE_SRV:
            return f"mongodb+srv://{user}:{password}@{self.MONGO_SERVER}/{self.MONGO_DB}"
        else:
            return f"mongodb://{user}:{password}@{self.MONGO_SERVER}:{self.MONGO_PORT}/{self.MONGO_DB}?authSource=admin"


settings = Settings()

print("MongoDB URI:", settings.mongo_database_uri)
print("MongoDB Database:", settings.MONGO_DB)
