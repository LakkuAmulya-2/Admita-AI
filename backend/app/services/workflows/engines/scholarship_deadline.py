from typing import Any
from app.db.session import SessionLocal
from app.db.models import Scholarship, Notification, WorkflowRun

class ScholarshipDeadlineTracker:
    def run(self, user_id: int) -> dict[str, Any]:
        with SessionLocal() as db:
            scholarships = db.query(Scholarship).all()
            upcoming = [s for s in scholarships if s.deadline]
            if not upcoming:
                status = "no_eligible_scholarships"
            else:
                status = "matched"
                for scholarship in upcoming:
                    notification = Notification(
                        user_id=user_id,
                        title="Scholarship deadline reminder",
                        message=f"{scholarship.title} deadline is {scholarship.deadline}",
                        channel="email",
                    )
                    db.add(notification)
            run = WorkflowRun(user_id=user_id, workflow_name="scholarship_deadline_tracker", status=status)
            db.add(run)
            db.commit()
            db.refresh(run)
            return {"status": status, "count": len(upcoming)}
