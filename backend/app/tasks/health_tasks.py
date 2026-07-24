from app.tasks.celery_app import celery_app


@celery_app.task(name="campuslink.worker.ping")
def ping() -> dict[str, str]:
    return {"status": "ok"}

