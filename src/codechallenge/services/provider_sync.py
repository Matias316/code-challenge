import xml.etree.ElementTree as ET
from datetime import datetime, timezone

from codechallenge.core.logger import logger
from codechallenge.models import BasePlan, Plan, Zone
from codechallenge.core.db import SessionLocal

from codechallenge.utils.dateutils import parse_iso_datetime
from codechallenge.utils.provider_client import fetch_with_retries

def parse_and_store(xml_data: str, db):
    tree = ET.fromstring(xml_data)
    now = datetime.now(timezone.utc)

    for base_el in tree.findall(".//base_plan"):
        base_plan_id = base_el.get("base_plan_id")
        sell_mode = base_el.get("sell_mode")
        title = base_el.get("title")
        organizer_company_id = base_el.get("organizer_company_id")

        logger.debug(f"[BASE] Processing base_plan_id={base_plan_id}, title={title}, sell_mode={sell_mode}")

        base = db.query(BasePlan).filter_by(provider_id=base_plan_id).first()
        if not base:
            base = BasePlan(provider_id=base_plan_id)

        base.title = title
        base.sell_mode = sell_mode
        base.organizer_company_id = organizer_company_id
        base.last_seen_at = now
        db.add(base)
        db.flush() # Required to generate autoincremental base.id used in next loop

        for plan_el in base_el.findall("plan"):

            plan_id = plan_el.get("plan_id")
            logger.debug(f"  [PLAN] Processing plan_id={plan_id} under base_plan_id={base_plan_id}")

            try:

                plan = db.query(Plan).filter_by(provider_id=plan_id, base_plan_id=base.id).first()
                if not plan:
                    plan = Plan(provider_id=plan_id, base_plan_id=base.id)

                plan.plan_start_date = parse_iso_datetime(plan_el.get("plan_start_date"))
                plan.plan_end_date = parse_iso_datetime(plan_el.get("plan_end_date"))
                plan.sell_from = parse_iso_datetime(plan_el.get("sell_from"))
                plan.sell_to = parse_iso_datetime(plan_el.get("sell_to"))


                # If any of these are None, likely due to bad format — skip this plan
                if not all([plan.plan_start_date, plan.plan_end_date, plan.sell_from, plan.sell_to]):
                    logger.warning(f"Skipping plan {plan_id} due to invalid datetime values.")
                    continue


                plan.sold_out = plan_el.get("sold_out") == "true"
                db.add(plan)
                db.flush() # Required to generate autoincremental plan.id used in next loop

                for zone_el in plan_el.findall("zone"):
                    zone_key = f"{plan.id}_{zone_el.get('zone_id')}"
                    zone = db.query(Zone).filter_by(zone_id=zone_key).first()
                    if not zone:
                        zone = Zone(plan_id=plan.id, zone_id=zone_key)

                    zone.name = zone_el.get("name")
                    zone.capacity = int(zone_el.get("capacity", 0))
                    zone.price = float(zone_el.get("price", 0))
                    zone.numbered = zone_el.get("numbered") == "true"
                    db.add(zone)
            except Exception as e:
                logger.error(f"Failed to process plan {plan_el.get('plan_id')}: {e}")
                continue  # Skip this plan only, continue with the next

    # No deletions done — if a plan/base is missing, we just don’t update its last_seen_at
    db.commit()


def sync_plans_from_provider():
    db = SessionLocal()
    try:
        xml_data = fetch_with_retries()
        parse_and_store(xml_data, db)
    except Exception as e:
        db.rollback()
        logger.error(f"Sync failed: {e}")




