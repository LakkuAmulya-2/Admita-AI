from app.agents.shared import AgentContext, AgentResponse
from app.db.session import SessionLocal
from app.services.mcp.db_queries import search_scholarships


class ScholarshipAgent:
    def execute(self, context: AgentContext) -> AgentResponse:
        response = AgentResponse(agent_name="ScholarshipAgent")
        with SessionLocal() as db:
            rows = search_scholarships(db, getattr(context, "query", None), limit=10)
        response.payload["scholarships"] = rows
        response.confidence = 0.85 if rows else 0.3
        response.logs.append(f"Found {len(rows)} scholarships from database")
        return response
