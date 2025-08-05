from codechallenge.services.provider_sync import parse_and_store
from codechallenge.utils.xml_loader import load_sample_xml
from codechallenge.models import BasePlan, Plan

def test_parse_valid_xml(db_session):
    xml_data = load_sample_xml("sample_provider_response_1.xml")
    parse_and_store(xml_data, db_session)

    # Assertions
    base_plans = db_session.query(BasePlan).all()
    plans = db_session.query(Plan).all()

    assert len(base_plans) == 3
    assert len(plans) == 4


def test_consecutive_syncs_preserve_existing_data(db_session):
    xml1 = load_sample_xml("sample_provider_response_1.xml")
    xml2 = load_sample_xml("sample_provider_response_2.xml")
    xml3 = load_sample_xml("sample_provider_response_3.xml")

    parse_and_store(xml1, db_session)
    base_plans_initial_count = db_session.query(BasePlan).count()
    assert base_plans_initial_count == 3 # "Camela en Concerto" / "Pantomima full" / "Los Morancos"

    parse_and_store(xml2, db_session)
    all_base_plan_titles = [p.title for p in db_session.query(BasePlan).all()]
    assert "Pantomima Full" in all_base_plan_titles # Verify "Pantomima full" is preserved, even though is not received in second sync

    parse_and_store(xml3, db_session)
    base_plans_final_count = db_session.query(BasePlan).count()
    assert base_plans_final_count > base_plans_initial_count  # "Tributo a Juanito Valderrama" was added in 2nd sync
