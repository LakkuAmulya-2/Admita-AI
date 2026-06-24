from app.agents.shared import AgentContext, AgentResponse
from app.db.session import SessionLocal
from app.services.mcp.db_queries import search_exams


class ExamAgent:
    def execute(self, context: AgentContext) -> AgentResponse:
        response = AgentResponse(agent_name="ExamAgent")
        with SessionLocal() as db:
            rows = search_exams(db, getattr(context, "query", None), limit=10)
        response.payload["exams"] = rows
        response.confidence = 0.85 if rows else 0.3
        response.logs.append(f"Found {len(rows)} exams from database")
        return response
