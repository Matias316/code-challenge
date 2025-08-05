from datetime import datetime, timezone
from codechallenge.models import BasePlan, Plan, Zone

def test_baseplan_plan_zone_relationships(db_session):
    base_plan = BasePlan(
        provider_id="rel-123",
        title="Relational Show",
        sell_mode="online",
        organizer_company_id="relco",
        last_seen_at=datetime.now(timezone.utc)
    )
    db_session.add(base_plan)
    db_session.commit()

    plan = Plan(
        provider_id="rel-123-plan",
        base_plan_id=base_plan.id,
        plan_start_date=datetime(2025, 7, 1, 19, 0),
        plan_end_date=datetime(2025, 7, 1, 21, 0),
        sell_from=datetime(2025, 6, 15),
        sell_to=datetime(2025, 6, 30),
        sold_out=False
    )
    db_session.add(plan)
    db_session.commit()

    zone1 = Zone(plan_id=plan.id, zone_id="zone-a", name="VIP", capacity=10, price=120.00, numbered=True)
    zone2 = Zone(plan_id=plan.id, zone_id="zone-b", name="General", capacity=200, price=50.00, numbered=False)

    db_session.add_all([zone1, zone2])
    db_session.commit()

    # Verify relationships
    assert plan in base_plan.plans
    assert zone1 in plan.zones
    assert zone2 in plan.zones
    assert plan.base_plan is base_plan
