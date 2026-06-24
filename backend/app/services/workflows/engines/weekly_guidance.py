from typing import Any

from app.db.models import Notification, StudentProfile, WorkflowRun
from app.db.session import SessionLocal
from app.services.mcp.db_queries import search_exams, search_scholarships


class WeeklyGuidance:
    """LLM-generated weekly digest from real DB data — no static stub messages."""

    def run(self, user_id: int) -> dict[str, Any]:
        with SessionLocal() as db:
            profile = db.query(StudentProfile).filter(StudentProfile.user_id == user_id).first()
            scholarships = search_scholarships(db, limit=5)
            exams = search_exams(db, limit=5)

            profile_data = {
                "board": profile.board if profile else None,
                "grade": profile.grade if profile else None,
                "stream": profile.stream if profile else None,
            }

            try:
                from app.core.llm import get_chat_model

                llm = get_chat_model()
                prompt = (
                    "Write a concise weekly education guidance digest for an Indian student.\n"
                    f"Profile: {profile_data}\n"
                    f"Scholarships in DB: {scholarships}\n"
                    f"Exams in DB: {exams}\n"
                    "Highlight deadlines, college fit, and next actions. Max 150 words."
                )
                message = llm.invoke(prompt).content
                status = "completed"
            except Exception:
                status = "completed_fallback"
                message = (
                    f"Weekly digest: {len(scholarships)} scholarships and {len(exams)} exams tracked. "
                    "Set OPENAI_API_KEY for AI-generated guidance."
                )

            notification = Notification(
                user_id=user_id,
                title="Weekly Guidance Report",
                message=message,
                channel="email",
            )
            db.add(notification)
            run = WorkflowRun(user_id=user_id, workflow_name="weekly_guidance", status=status)
            db.add(run)
            db.commit()
            db.refresh(run)
            return {"status": status, "message": message}
