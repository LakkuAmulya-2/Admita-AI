from app.agents.shared import AgentContext, AgentResponse
from app.services.rag.query_planner import QueryPlanner

class PlannerAgent:
    def __init__(self, planner: QueryPlanner):
        self.planner = planner

    def execute(self, context: AgentContext) -> AgentResponse:
        result = self.planner.plan(context.query or "")
        response = AgentResponse(agent_name="PlannerAgent", payload={"plan": result}, confidence=0.9)
        response.logs.append("Query planner completed")
        return response
