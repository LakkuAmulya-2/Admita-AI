from app.agents.shared import AgentContext, AgentResponse
from app.db.session import SessionLocal
from app.services.mcp.db_queries import user_admissions


class AdmissionAgent:
    def execute(self, context: AgentContext) -> AgentResponse:
        response = AgentResponse(agent_name="AdmissionAgent")
        user_id = getattr(context, "user_id", None)
        with SessionLocal() as db:
            rows = user_admissions(db, user_id) if user_id else []
        response.payload["admissions"] = rows
        response.confidence = 0.85 if rows else 0.4
        response.logs.append(f"Loaded {len(rows)} admission records from database")
        return response
