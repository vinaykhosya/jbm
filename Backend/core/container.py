# containers/container.py
from dependency_injector import containers, providers
from components.users.service import UserService
from components.users.dal import UserDAL
from components.inventory_master.service import InventoryService
from components.inventory_master.dal import InventoryDAL
from databases.mongodb import MongoDB
from configs.config import settings
from components.media.service import MinioUploader

class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(modules=[
        "components.users.controller",
        "components.inventory_master.controller",
        "components.media.controller",
    ])

    mongo_db = providers.Singleton(
        MongoDB,
        uri=settings.mongo_database_uri,
        db_name=settings.MONGO_DB
    )

    minio_service = providers.Factory(MinioUploader)

    user_dal = providers.Factory(UserDAL)
    user_service = providers.Factory(UserService, user_dal=user_dal, media_upload=minio_service)

    inventory_dal = providers.Factory(InventoryDAL)
    inventory_service = providers.Factory(InventoryService, inventory_dal=inventory_dal)

