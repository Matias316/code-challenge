from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from codechallenge.services.provider_sync import sync_plans_from_provider
from codechallenge.core.db import get_db, SessionLocal
from datetime import datetime
from codechallenge.models import Plan, BasePlan
from codechallenge.schemas import PlanListResponse

router = APIRouter()

@router.get("/", include_in_schema=False)
def health_check():
    return {"message": "OK"}

# Manually trigger sync - Endpoint not available in swagger and should be protected
@router.post("/sync", include_in_schema=False, status_code=202)
def trigger_sync(db: Session = Depends(get_db)):
    try:
        sync_plans_from_provider()
        return {"detail": "Sync started successfully."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Sync failed: {str(e)}")

@router.get("/search", summary="List the available plans on a time range.", response_model=PlanListResponse)
def get_plans(
    starts_at: datetime = Query(..., description="Return only plans that starts after this date",  examples="2017-07-21T17:32:28Z"),
    ends_at: datetime = Query(..., description="Return only plans that finishes before this date",  examples="2017-08-21T17:32:28Z"),
):
    db: Session = SessionLocal()
    try:
        plans = (
            db.query(Plan)
            .options(joinedload(Plan.zones))
            .join(BasePlan, BasePlan.id == Plan.base_plan_id)
            .filter(
                BasePlan.sell_mode == "online",
                Plan.plan_start_date >= starts_at,
                Plan.plan_end_date <= ends_at,
            )
            .all()
        )

        results = []
        for plan in plans:
            base = plan.base_plan
            plan_data = {
                "base_plan_id": base.provider_id,
                "title": base.title,
                "sell_mode": base.sell_mode,
                "organizer_company_id": base.organizer_company_id,
                "plan_id": plan.provider_id,
                "plan_start_date": plan.plan_start_date.isoformat() if plan.plan_start_date else None,
                "plan_end_date": plan.plan_end_date.isoformat() if plan.plan_end_date else None,
                "sell_from": plan.sell_from.isoformat() if plan.sell_from else None,
                "sell_to": plan.sell_to.isoformat() if plan.sell_to else None,
                "sold_out": plan.sold_out,
                "zones": [
                    {
                        "zone_id": zone.zone_id,
                        "name": zone.name,
                        "capacity": zone.capacity,
                        "price": zone.price,
                        "numbered": zone.numbered,
                    }
                    for zone in plan.zones
                ],
            }
            results.append(plan_data)

        return {"plans": results}

    finally:
        db.close()
