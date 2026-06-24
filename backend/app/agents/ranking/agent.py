from app.agents.shared import AgentContext, AgentResponse

class RankingAgent:
    def execute(self, context: AgentContext) -> AgentResponse:
        response = AgentResponse(agent_name="RankingAgent")
        ranked = sorted(context.recommendations, key=lambda item: item.get("score", 0), reverse=True)
        response.payload["ranked_recommendations"] = ranked
        response.confidence = 0.9
        response.logs.append("Recommendations ranked")
        return response
