from codechallenge.tasks.celery_app import celery_app
from codechallenge.services.provider_sync import sync_plans_from_provider

@celery_app.task
def sync_provider_data():
    sync_plans_from_provider()
