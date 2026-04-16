from datetime import datetime
from pydantic import BaseModel, Field


class AlertResponse(BaseModel):
    id: int
    product_id: int = Field(gt=0)
    alert_message: str
    timestamp: datetime
