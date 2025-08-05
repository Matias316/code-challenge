from codechallenge.core.db import Base
from sqlalchemy import Column, Integer, ForeignKey, String, DateTime, Boolean, UniqueConstraint
from sqlalchemy.orm import relationship

class Plan(Base):
    __tablename__ = "plans"

    id = Column(Integer, primary_key=True, index=True)
    provider_id = Column(String, nullable=False)
    base_plan_id = Column(Integer, ForeignKey("base_plans.id"), nullable=False)
    plan_start_date = Column(DateTime)
    plan_end_date = Column(DateTime)
    sell_from = Column(DateTime)
    sell_to = Column(DateTime)
    sold_out = Column(Boolean)

    base_plan = relationship("BasePlan", back_populates="plans")
    zones = relationship("Zone", back_populates="plan", cascade="all, delete-orphan")

    __table_args__ = (
        UniqueConstraint("provider_id", "base_plan_id", name="uq_plan_provider_base"),
    )