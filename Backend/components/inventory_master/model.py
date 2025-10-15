from datetime import datetime, timezone
from typing import Optional

from beanie import Document, PydanticObjectId
from pydantic import BaseModel
from pydantic import Field


class Inventory(Document):
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_category: Optional[str] = None
    item_current_stock: Optional[int] = None
    item_units: Optional[str] = None
    item_minimum_value: Optional[int] = None
    usage_per_day: Optional[int] = None
    send_alert: Optional[bool] = None
    created_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "inventory_master"

    class Config:
        from_attributes = True


class AddInventoryRequest(BaseModel):
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_category: Optional[str] = None
    item_current_stock: Optional[int] = None
    item_units: Optional[str] = None
    item_minimum_value: Optional[int] = None
    usage_per_day: Optional[int] = None
    send_alert: Optional[bool] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] =None

    class Config:
        from_attributes = True


class InventoryDetailedResponse(BaseModel):
    id: Optional[PydanticObjectId] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_category: Optional[str] = None
    item_current_stock: Optional[int] = None
    item_units: Optional[str] = None
    item_minimum_value: Optional[int] = None
    usage_per_day: Optional[int] = None
    send_alert: Optional[bool] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class UpdateInventoryRequest(BaseModel):
    item_name: Optional[str] = None
    item_category: Optional[str] = None
    item_current_stock: Optional[int] = None
    item_units: Optional[str] = None
    item_minimum_value: Optional[int] = None
    usage_per_day: Optional[int] = None
    send_alert: Optional[bool] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True