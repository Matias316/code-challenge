from typing import List
from pydantic import BaseModel
from .plan import PlanSchema

class PlanListResponse(BaseModel):
    plans: List[PlanSchema]