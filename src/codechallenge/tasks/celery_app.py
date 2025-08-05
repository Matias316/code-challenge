from celery import Celery
from codechallenge.core.celery import CELERY_BROKER_URL, CELERY_TASK_SCHEDULE_SECONDS

celery_app = Celery("codechallenge")

celery_app.conf.update(
    broker_url=CELERY_BROKER_URL,
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    beat_schedule={
        "sync-provider-every-x-minutes": {
            "task": "codechallenge.tasks.sync_provider_data.sync_provider_data",
            "schedule": CELERY_TASK_SCHEDULE_SECONDS,
        }
    }
)

import codechallenge.tasks.sync_provider_data # noqa: F401 E402
celery_app.autodiscover_tasks(["codechallenge.tasks"])
