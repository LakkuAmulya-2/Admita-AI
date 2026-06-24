from typing import Any

from app.db.session import SessionLocal
from app.services.mcp.db_queries import get_college_by_name, search_colleges


class CollegeMCP:
    def search_college(self, payload: dict[str, Any]) -> dict[str, Any]:
        name = payload.get("college_name", "")
        with SessionLocal() as db:
            college = get_college_by_name(db, name) if name else None
            if college:
                return college
            rows = search_colleges(db, name or None, limit=1)
            return rows[0] if rows else {"error": "College not found"}

    def list_colleges(self, payload: dict[str, Any]) -> dict[str, Any]:
        query = payload.get("query", "")
        with SessionLocal() as db:
            return {"colleges": search_colleges(db, query or None, limit=20)}
