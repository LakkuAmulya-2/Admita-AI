from app.agents.shared import AgentContext, AgentResponse

class CourseAgent:
    def execute(self, context: AgentContext) -> AgentResponse:
        response = AgentResponse(agent_name="CourseAgent")
        response.payload["courses"] = [
            {"name": "B.Tech Computer Science", "fit": 0.88},
            {"name": "B.Sc Data Science", "fit": 0.81},
        ]
        response.confidence = 0.85
        response.logs.append("Course recommendations generated")
        return response
