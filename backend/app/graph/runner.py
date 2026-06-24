import uuid
from typing import Any

from langchain_core.messages import HumanMessage

from app.core.config import settings
from app.graph.builder import get_graph
from app.graph.state import GraphState


def _thread_config(thread_id: str) -> dict:
    return {"configurable": {"thread_id": thread_id}}


def _initial_state(user_id: int, query: str, user_profile: dict) -> GraphState:
    return {
        "messages": [HumanMessage(content=query)],
        "user_id": user_id,
        "query": query,
        "user_profile": user_profile,
        "route_plan": [],
        "agent_index": 0,
        "agent_outputs": {},
        "handoff_chain": [],
        "rag_context": [],
        "draft_answer": "",
        "final_answer": "",
        "confidence": 0.0,
        "replan_count": 0,
        "human_feedback": None,
        "human_approved": None,
        "status": "started",
    }


def _format_result(tid: str, result: dict, interrupted: bool) -> dict[str, Any]:
    return {
        "thread_id": tid,
        "status": "interrupted" if interrupted else result.get("status", "completed"),
        "answer": result.get("draft_answer") or result.get("final_answer", ""),
        "confidence": result.get("confidence", 0.0),
        "agents": result.get("agent_outputs", {}),
        "route_plan": result.get("route_plan", []),
        "handoff_chain": result.get("handoff_chain", []),
        "rag_context": result.get("rag_context", []),
        "draft_answer": result.get("draft_answer", ""),
        "needs_review": interrupted,
    }


def run_agent_graph(user_id: int, query: str, user_profile: dict, thread_id: str | None = None) -> dict[str, Any]:
    graph = get_graph()
    tid = thread_id or str(uuid.uuid4())
    config = _thread_config(tid)

    result = graph.invoke(_initial_state(user_id, query, user_profile), config)
    snapshot = graph.get_state(config)
    interrupted = bool(snapshot.next) and settings.HUMAN_IN_THE_LOOP
    return _format_result(tid, result, interrupted)


def resume_agent_graph(thread_id: str, approved: bool, feedback: str | None = None) -> dict[str, Any]:
    graph = get_graph()
    config = _thread_config(thread_id)

    graph.update_state(
        config,
        {
            "human_approved": approved,
            "human_feedback": feedback or "",
        },
    )

    result = graph.invoke(None, config)
    snapshot = graph.get_state(config)
    interrupted = bool(snapshot.next) and settings.HUMAN_IN_THE_LOOP
    return _format_result(thread_id, result, interrupted)
