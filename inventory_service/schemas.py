from datetime import datetime

from pydantic import BaseModel, Field


class InventoryAdd(BaseModel):
    product_id: int = Field(gt=0)
    quantity: int = Field(gt=0)


class InventoryRemove(BaseModel):
    product_id: int = Field(gt=0)
    quantity: int = Field(gt=0)


class InventoryResponse(BaseModel):
    product_id: int
    quantity: int
    updated_at: datetime
