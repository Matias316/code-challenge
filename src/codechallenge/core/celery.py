import os
from dotenv import load_dotenv

load_dotenv()

CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", "pyamqp://guest@rabbitmq//")
CELERY_TASK_SCHEDULE_SECONDS = float(os.getenv("CELERY_TASK_SCHEDULE_SECONDS", 300))
