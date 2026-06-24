from typing import Annotated, Any, TypedDict

from langgraph.graph.message import add_messages


class GraphState(TypedDict):
    messages: Annotated[list, add_messages]
    user_id: int
    query: str
    user_profile: dict[str, Any]
    route_plan: list[str]
    agent_index: int
    agent_outputs: dict[str, Any]
    handoff_chain: list[str]
    rag_context: list[str]
    draft_answer: str
    final_answer: str
    confidence: float
    replan_count: int
    human_feedback: str | None
    human_approved: bool | None
    status: str
