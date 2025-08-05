from codechallenge.core.db import Base
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship

class BasePlan(Base):
    __tablename__ = "base_plans"

    id = Column(Integer, primary_key=True)
    provider_id = Column(String, unique=True, index=True)
    title = Column(String)
    sell_mode = Column(String)
    organizer_company_id = Column(String, nullable=True)
    last_seen_at = Column(DateTime)

    plans = relationship("Plan", back_populates="base_plan", cascade="all, delete-orphan")
