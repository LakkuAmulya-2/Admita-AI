import json
from collections.abc import Callable

import httpx
from langchain_core.tools import tool

from app.core.config import settings
from app.db.session import SessionLocal
from app.services.mcp.db_queries import (
    get_college_by_name,
    search_colleges,
    search_exams,
    search_scholarships,
    user_admissions,
)

AGENT_TOOL_NAMES: dict[str, list[str]] = {
    "college": ["list_colleges", "get_college_details", "knowledge_base_search", "mcp_college_search"],
    "scholarship": ["list_scholarships", "knowledge_base_search", "mcp_scholarship_lookup"],
    "exam": ["list_exams", "knowledge_base_search"],
    "admission": ["my_admissions", "mcp_admission_track", "list_colleges"],
    "course": ["list_colleges", "get_college_details", "knowledge_base_search"],
}


def build_tools(user_id: int, rag_search_fn: Callable[[str, str], str]):
    """Build all LangChain tools bound to user context and live DB/MCP data."""

    @tool
    def list_colleges(query: str = "") -> str:
        """Search colleges in the database by name, city, or state."""
        with SessionLocal() as db:
            return json.dumps(search_colleges(db, query or None), default=str)

    @tool
    def get_college_details(college_name: str) -> str:
        """Get detailed information about a specific college by name."""
        with SessionLocal() as db:
            result = get_college_by_name(db, college_name)
            return json.dumps(result or {"error": "College not found"}, default=str)

    @tool
    def list_scholarships(query: str = "") -> str:
        """Search scholarships by title or eligibility criteria."""
        with SessionLocal() as db:
            return json.dumps(search_scholarships(db, query or None), default=str)

    @tool
    def list_exams(query: str = "") -> str:
        """Search entrance exams by name or syllabus topic."""
        with SessionLocal() as db:
            return json.dumps(search_exams(db, query or None), default=str)

    @tool
    def my_admissions() -> str:
        """List the current student's admission applications and statuses."""
        with SessionLocal() as db:
            return json.dumps(user_admissions(db, user_id), default=str)

    @tool
    def knowledge_base_search(query: str, collection: str = "colleges") -> str:
        """Semantic search over ingested education documents in Qdrant (RAG)."""
        return rag_search_fn(query, collection)

    @tool
    def mcp_college_search(college_name: str) -> str:
        """Call the College MCP microservice for enriched college data."""
        try:
            with httpx.Client(timeout=8.0) as client:
                r = client.post(
                    f"{settings.MCP_COLLEGE_URL.rstrip('/')}/search",
                    json={"college_name": college_name},
                )
                r.raise_for_status()
                return json.dumps(r.json())
        except Exception as exc:
            with SessionLocal() as db:
                return json.dumps(get_college_by_name(db, college_name) or {"error": str(exc)}, default=str)

    @tool
    def mcp_scholarship_lookup(scholarship: str = "") -> str:
        """Call the Scholarship MCP microservice."""
        try:
            with httpx.Client(timeout=8.0) as client:
                r = client.post(
                    f"{settings.MCP_SCHOLARSHIP_URL.rstrip('/')}/get",
                    json={"scholarship": scholarship},
                )
                r.raise_for_status()
                return json.dumps(r.json())
        except Exception as exc:
            with SessionLocal() as db:
                rows = search_scholarships(db, scholarship or None, limit=3)
                return json.dumps(rows or {"error": str(exc)}, default=str)

    @tool
    def mcp_admission_track(college: str = "") -> str:
        """Call the Admission MCP microservice to track application status."""
        try:
            with httpx.Client(timeout=8.0) as client:
                r = client.post(
                    f"{settings.MCP_ADMISSION_URL.rstrip('/')}/track",
                    json={"college": college, "user_id": user_id},
                )
                r.raise_for_status()
                return json.dumps(r.json())
        except Exception as exc:
            with SessionLocal() as db:
                return json.dumps(user_admissions(db, user_id) or {"error": str(exc)}, default=str)

    registry = {
        "list_colleges": list_colleges,
        "get_college_details": get_college_details,
        "list_scholarships": list_scholarships,
        "list_exams": list_exams,
        "my_admissions": my_admissions,
        "knowledge_base_search": knowledge_base_search,
        "mcp_college_search": mcp_college_search,
        "mcp_scholarship_lookup": mcp_scholarship_lookup,
        "mcp_admission_track": mcp_admission_track,
    }
    return registry


def tools_for_agent(agent_name: str, user_id: int, rag_search_fn: Callable[[str, str], str]) -> list:
    """Return the tool subset for a specialist agent (ReAct loop)."""
    registry = build_tools(user_id, rag_search_fn)
    names = AGENT_TOOL_NAMES.get(agent_name, list(registry.keys()))
    return [registry[n] for n in names if n in registry]
