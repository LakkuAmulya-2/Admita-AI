from typing import Any

from app.db.session import SessionLocal
from app.services.mcp.db_queries import search_scholarships


class ScholarshipMCP:
    def get_scholarship(self, payload: dict[str, Any]) -> dict[str, Any]:
        title = payload.get("scholarship", "")
        with SessionLocal() as db:
            rows = search_scholarships(db, title or None, limit=1)
            return rows[0] if rows else {"error": "Scholarship not found"}

    def list_eligible(self, payload: dict[str, Any]) -> dict[str, Any]:
        query = payload.get("query", "")
        with SessionLocal() as db:
            return {"eligible_scholarships": search_scholarships(db, query or None, limit=20)}
