from app.agents.shared import AgentContext, AgentResponse

class ValidationAgent:
    def execute(self, context: AgentContext) -> AgentResponse:
        response = AgentResponse(agent_name="ValidationAgent")
        valid_context = [ctx for ctx in context.candidate_context if ctx.get("source")]
        response.payload["validated_context"] = valid_context
        response.confidence = 0.88
        response.logs.append(f"Validated {len(valid_context)} context documents")
        return response
