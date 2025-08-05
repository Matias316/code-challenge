from pydantic import BaseModel, Field

class ZoneSchema(BaseModel):
    zone_id: str = Field(..., description="Unique zone identifier", example="123_1")
    name: str = Field(..., example="VIP Zone")
    capacity: int = Field(..., example=100)
    price: float = Field(..., example=49.99)
    numbered: bool = Field(..., example=True)

    class Config:
        orm_mode = True
