from codechallenge.models import BasePlan

def test_base_plan_model(db_session):
    base_plan = BasePlan(
        provider_id="291",
        title="Camela en concierto",
        sell_mode="online",
        organizer_company_id="123",
        last_seen_at=None
    )

    db_session.add(base_plan)
    db_session.commit()

    found = db_session.query(BasePlan).filter_by(title="Camela en concierto").first()

    assert found is not None
    assert found.provider_id == "291"
    assert found.sell_mode == "online"
