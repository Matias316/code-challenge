from datetime import datetime, timezone
from codechallenge.models import BasePlan, Plan

def test_plan_creation(db_session):
    base_plan = BasePlan(
        provider_id="999",
        title="Test Show",
        sell_mode="online",
        organizer_company_id="999",
        last_seen_at=datetime.now(timezone.utc)
    )
    db_session.add(base_plan)
    db_session.commit()

    plan = Plan(
        provider_id="999-plan",
        base_plan_id=base_plan.id,
        plan_start_date=datetime(2025, 6, 30, 21, 0),
        plan_end_date=datetime(2025, 6, 30, 23, 0),
        sell_from=datetime(2025, 6, 1),
        sell_to=datetime(2025, 6, 29),
        sold_out=False
    )
    db_session.add(plan)
    db_session.commit()

    found = db_session.query(Plan).filter_by(provider_id="999-plan").first()
    assert found is not None
    assert found.base_plan_id == base_plan.id
    assert found.sold_out is False
