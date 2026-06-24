from typing import Any

from app.db.session import SessionLocal
from app.services.mcp.db_queries import user_admissions


class AdmissionMCP:
    def track_application(self, payload: dict[str, Any]) -> dict[str, Any]:
        user_id = payload.get("user_id")
        college = payload.get("college", "")
        with SessionLocal() as db:
            admissions = user_admissions(db, user_id) if user_id else []
            if college:
                match = next((a for a in admissions if college.lower() in (a.get("college") or "").lower()), None)
                if match:
                    return match
            if admissions:
                return admissions[0]
            return {"error": "No admission records found", "college": college}
