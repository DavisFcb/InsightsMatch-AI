from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class OpportunityBase(BaseModel):
    opportunity_type: str
    title: str
    description: str
    potential_value: Optional[float] = None
    priority: str = Field(..., pattern="^(low|medium|high|critical)$")
    insight_summary: str
    recommended_action: str
    data_points: Optional[str] = None  # JSON string


class OpportunityCreate(OpportunityBase):
    is_active: bool = True
    expires_at: Optional[datetime] = None


class OpportunityResponse(OpportunityBase):
    id: int
    is_active: bool
    created_at: datetime
    expires_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class OpportunitySwipeBase(BaseModel):
    opportunity_id: int
    business_unit_id: str
    action: str = Field(..., pattern="^(interested|not_now|dismissed)$")
    notes: Optional[str] = None


class OpportunitySwipeCreate(OpportunitySwipeBase):
    pass


class OpportunitySwipeResponse(OpportunitySwipeBase):
    id: int
    swiped_at: datetime

    class Config:
        from_attributes = True


# Response for RM Dashboard
class OpportunityWithSwipes(OpportunityResponse):
    """Opportunity with swipe statistics for RM view."""
    interested_count: int = 0
    not_now_count: int = 0
    dismissed_count: int = 0
    total_views: int = 0
