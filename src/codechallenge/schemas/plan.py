from typing import List, Optional
from datetime import datetime
from .zone import ZoneSchema
from pydantic import BaseModel, Field

class PlanSchema(BaseModel):
    base_plan_id: int = Field(..., example=123)
    title: str = Field(..., example="Concert at the Park")
    sell_mode: str = Field(..., example="online")
    organizer_company_id: Optional[str] = Field(None, example="456")
    plan_id: str = Field(..., example="789")
    plan_start_date: datetime = Field(..., example="2023-01-01T00:00:00Z")
    plan_end_date: datetime = Field(..., example="2023-01-02T00:00:00Z")
    sell_from: datetime = Field(..., example="2022-12-01T00:00:00Z")
    sell_to: datetime = Field(..., example="2022-12-31T23:59:00Z")
    sold_out: bool = Field(..., example=False)
    zones: List[ZoneSchema] = Field(..., description="List of zones within the plan")

    class Config:
        orm_mode = True

