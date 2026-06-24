import json

from app.agents.shared import AgentContext, AgentResponse
from app.db.session import SessionLocal
from app.services.mcp.db_queries import search_colleges


class CollegeAgent:
    """Delegates to live DB data (used by legacy orchestrator paths)."""

    def execute(self, context: AgentContext) -> AgentResponse:
        response = AgentResponse(agent_name="CollegeAgent")
        with SessionLocal() as db:
            colleges = search_colleges(db, context.query if hasattr(context, "query") else None, limit=10)
        response.payload["colleges"] = colleges
        response.confidence = 0.85 if colleges else 0.3
        response.logs.append(f"Found {len(colleges)} colleges from database")
        return response
