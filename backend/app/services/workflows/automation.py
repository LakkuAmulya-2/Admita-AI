import logging
from typing import Any

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

from app.core.config import settings
from app.db.models import User
from app.db.session import SessionLocal
from app.services.workflows import workflow_registry

logger = logging.getLogger(__name__)
_scheduler: BackgroundScheduler | None = None


def _run_all_workflows_for_active_users() -> None:
    with SessionLocal() as db:
        users = db.query(User).all()
        for user in users:
            for name, engine in workflow_registry.items():
                try:
                    engine.run(user.id)
                    logger.info("Workflow %s completed for user %s", name, user.id)
                except Exception as exc:
                    logger.warning("Workflow %s failed for user %s: %s", name, user.id, exc)


def start_workflow_scheduler() -> BackgroundScheduler | None:
    global _scheduler
    if not settings.WORKFLOW_CRON_ENABLED:
        return None
    if _scheduler and _scheduler.running:
        return _scheduler

    _scheduler = BackgroundScheduler()
    _scheduler.add_job(
        _run_all_workflows_for_active_users,
        CronTrigger(hour=settings.WORKFLOW_CRON_HOUR, minute=0),
        id="daily_workflows",
        replace_existing=True,
    )
    _scheduler.start()
    logger.info("Workflow scheduler started (daily at %s:00)", settings.WORKFLOW_CRON_HOUR)
    return _scheduler


def stop_workflow_scheduler() -> None:
    global _scheduler
    if _scheduler and _scheduler.running:
        _scheduler.shutdown(wait=False)
        _scheduler = None
