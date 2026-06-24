from datetime import datetime
from typing import Any
from app.db.session import SessionLocal
from app.db.models import Exam, Notification, WorkflowRun

class ExamReminder:
    def run(self, user_id: int) -> dict[str, Any]:
        with SessionLocal() as db:
            exams = db.query(Exam).all()
            reminders = []
            for exam in exams:
                reminders.append(exam)
                notification = Notification(
                    user_id=user_id,
                    title="Exam reminder",
                    message=f"{exam.name} is scheduled on {exam.date}",
                    channel="email",
                )
                db.add(notification)
            run = WorkflowRun(user_id=user_id, workflow_name="exam_reminder", status="completed" if exams else "idle")
            db.add(run)
            db.commit()
            db.refresh(run)
            return {"status": run.status, "count": len(reminders)}
