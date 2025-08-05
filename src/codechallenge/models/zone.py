from codechallenge.core.db import Base
from sqlalchemy import Column, Integer, ForeignKey, String, Float, Boolean
from sqlalchemy.orm import relationship

class Zone(Base):
    __tablename__ = "zones"

    id = Column(Integer, primary_key=True)
    plan_id = Column(Integer, ForeignKey("plans.id"))
    zone_id = Column(String)
    name = Column(String)
    capacity = Column(Integer)
    price = Column(Float)
    numbered = Column(Boolean)

    plan = relationship("Plan", back_populates="zones")
