from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph

from app.core.config import settings
from app.graph.nodes import (
    after_synthesize,
    agent_handoff_node,
    human_review_node,
    rag_node,
    route_after_agent,
    should_replan,
    supervisor_node,
    synthesize_node,
)
from app.graph.state import GraphState

_checkpointer = MemorySaver()
_compiled_graph = None


def build_graph():
    """
    LangGraph state machine:
      supervisor (LLM routing)
        → agent_handoff loop (ReAct + agent-to-agent handoffs)
        → rag (vector retrieval)
        → synthesize (LLM)
        → human_review (interrupt) → replan or end
    """
    builder = StateGraph(GraphState)

    builder.add_node("supervisor", supervisor_node)
    builder.add_node("agent_handoff", agent_handoff_node)
    builder.add_node("rag", rag_node)
    builder.add_node("synthesize", synthesize_node)
    builder.add_node("human_review", human_review_node)

    builder.add_edge(START, "supervisor")
    builder.add_edge("supervisor", "agent_handoff")
    builder.add_conditional_edges(
        "agent_handoff",
        route_after_agent,
        {"next_agent": "agent_handoff", "rag": "rag"},
    )
    builder.add_edge("rag", "synthesize")

    if settings.HUMAN_IN_THE_LOOP:
        builder.add_conditional_edges("synthesize", after_synthesize, {"human_review": "human_review", "end": END})
        builder.add_conditional_edges("human_review", should_replan, {"replan": "supervisor", "end": END})
    else:
        builder.add_edge("synthesize", END)

    interrupt = ["human_review"] if settings.HUMAN_IN_THE_LOOP else []
    return builder.compile(checkpointer=_checkpointer, interrupt_before=interrupt)


def get_graph():
    global _compiled_graph
    if _compiled_graph is None:
        _compiled_graph = build_graph()
    return _compiled_graph
