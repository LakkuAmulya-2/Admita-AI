from typing import Any

from app.db.models import WorkflowRun
from app.db.session import SessionLocal


class WorkflowScheduler:
    def schedule(self, user_id: int, workflow_name: str, extra_data: dict[str, Any]) -> WorkflowRun:
        with SessionLocal() as db:
            run = WorkflowRun(
                user_id=user_id,
                workflow_name=workflow_name,
                status="scheduled",
                extra_data=extra_data,
            )
            db.add(run)
            db.commit()
            db.refresh(run)
            return run


scheduler = WorkflowScheduler()


def schedule_workflow(user_id: int, workflow_name: str, extra_data: dict[str, Any]) -> WorkflowRun:
    return scheduler.schedule(user_id, workflow_name, extra_data)
