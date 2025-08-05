from datetime import datetime, timezone
from codechallenge.models import BasePlan, Plan, Zone

def test_zone_creation(db_session):
    base_plan = BasePlan(
        provider_id="777",
        title="Concert A",
        sell_mode="online",
        organizer_company_id="777",
        last_seen_at=datetime.now(timezone.utc)
    )
    db_session.add(base_plan)
    db_session.commit()

    plan = Plan(
        provider_id="777-plan",
        base_plan_id=base_plan.id,
        plan_start_date=datetime(2025, 6, 30, 20, 0),
        plan_end_date=datetime(2025, 6, 30, 22, 0),
        sell_from=datetime(2025, 6, 1),
        sell_to=datetime(2025, 6, 30),
        sold_out=False
    )
    db_session.add(plan)
    db_session.commit()

    zone = Zone(
        plan_id=plan.id,
        zone_id="z-1",
        name="Platea",
        capacity=100,
        price=50.00,
        numbered=True
    )
    db_session.add(zone)
    db_session.commit()

    found = db_session.query(Zone).filter_by(zone_id="z-1").first()
    assert found is not None
    assert found.plan_id == plan.id
    assert found.name == "Platea"
