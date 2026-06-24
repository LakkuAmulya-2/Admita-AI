from typing import Any

from app.agents.shared import AgentContext, AgentResponse
from app.services.mcp.hybrid_client import HybridMCPClient


class SupervisorAgent:
    def __init__(self, mcp_client: HybridMCPClient):
        self.mcp_client = mcp_client

    def execute(self, context: AgentContext) -> AgentResponse:
        response = AgentResponse(agent_name="SupervisorAgent")
        response.logs.append("Supervisor agent started")
        response.payload["profile_summary"] = {
            "language": context.language,
            "preferences": context.user_profile.get("preferences", {}),
        }

        query = (context.query or "").lower()
        if "scholarship" in query:
            response.payload["target_agents"] = ["scholarship", "college", "admission"]
        elif "exam" in query or "jee" in query or "neet" in query:
            response.payload["target_agents"] = ["exam", "course", "college"]
        elif "admission" in query:
            response.payload["target_agents"] = ["admission", "college", "validation"]
        else:
            response.payload["target_agents"] = ["course", "college", "scholarship", "exam", "admission", "ranking"]

        try:
            colleges = self.mcp_client.call("college", "list_colleges", {})
            response.payload["mcp_colleges"] = colleges.get("colleges", [])
        except Exception as exc:
            response.logs.append(f"MCP college lookup skipped: {exc}")

        response.confidence = 0.92
        response.logs.append(f"Target agents selected: {response.payload['target_agents']}")
        return response
