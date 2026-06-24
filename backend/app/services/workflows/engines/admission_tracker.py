from typing import Any

from app.db.models import Admission, Notification, WorkflowRun
from app.db.session import SessionLocal


class AdmissionTracker:
    def run(self, user_id: int) -> dict[str, Any]:
        with SessionLocal() as db:
            admissions = db.query(Admission).filter(Admission.user_id == user_id).all()
            updates = []
            for admission in admissions:
                if admission.application_status != "accepted":
                    updates.append(admission)
                    db.add(
                        Notification(
                            user_id=user_id,
                            title="Admission status update",
                            message=f"{admission.college.name} status is {admission.application_status}",
                            channel="in_app",
                        )
                    )
            run = WorkflowRun(
                user_id=user_id,
                workflow_name="admission_tracker",
                status="completed" if updates else "idle",
            )
            db.add(run)
            db.commit()
            db.refresh(run)
            return {"status": run.status, "count": len(updates)}
