from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class BusinessUnitBase(BaseModel):
    unit_id: str
    name: str
    currency: str
    location_city: Optional[str] = None
    location_lat: Optional[float] = None
    location_lng: Optional[float] = None


class BusinessUnitCreate(BusinessUnitBase):
    balance: float = 0.0


class BusinessUnitResponse(BusinessUnitBase):
    id: int
    balance: float
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
