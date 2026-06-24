import json
import re
from typing import Any

from langchain_core.messages import AIMessage, HumanMessage
from langgraph.prebuilt import create_react_agent

from app.core.config import settings
from app.core.llm import get_chat_model
from app.graph.state import GraphState
from app.graph.tools import tools_for_agent
from app.services.rag.langchain_rag import HANDOFF_PROMPT, ROUTING_PROMPT, SYNTHESIS_PROMPT, get_rag, rag_search_text

VALID_AGENTS = {"college", "scholarship", "exam", "admission", "course"}


def _parse_agent_list(text: str) -> list[str]:
    try:
        match = re.search(r"\[.*?\]", text, re.DOTALL)
        if match:
            agents = json.loads(match.group())
            return [a for a in agents if a in VALID_AGENTS]
    except Exception:
        pass
    lowered = text.lower()
    picked = [a for a in VALID_AGENTS if a in lowered]
    return picked or ["college", "scholarship"]


def supervisor_node(state: GraphState) -> dict[str, Any]:
    """LLM-driven routing — picks specialist agents and order for handoff chain."""
    llm = get_chat_model()
    prompt = ROUTING_PROMPT.format_messages(
        profile=json.dumps(state["user_profile"], default=str),
        query=state["query"],
        feedback=state.get("human_feedback") or "none",
        replan_count=state.get("replan_count", 0),
    )
    response = llm.invoke(prompt)
    agents = _parse_agent_list(response.content)
    return {
        "route_plan": agents,
        "agent_index": 0,
        "agent_outputs": {},
        "handoff_chain": [],
        "messages": [AIMessage(content=f"Supervisor routing handoff chain: {agents}")],
        "status": "routed",
    }


AGENT_PROMPTS = {
    "college": (
        "You are the College Agent. Use tools to find real colleges from the database and MCP. "
        "Return structured findings (names, rankings, fees, fit) for downstream agents."
    ),
    "scholarship": (
        "You are the Scholarship Agent. Use prior college findings and tools to find eligible "
        "scholarships with deadlines. Hand off actionable matches."
    ),
    "exam": (
        "You are the Exam Agent. Find relevant entrance exams and dates using tools and prior context."
    ),
    "admission": (
        "You are the Admission Agent. Check the student's applications and open deadlines via tools."
    ),
    "course": (
        "You are the Course Agent. Recommend courses based on profile, colleges, and prior agent findings."
    ),
}


def agent_handoff_node(state: GraphState) -> dict[str, Any]:
    """Run one ReAct specialist agent, passing prior agent outputs as handoff context."""
    plan = state.get("route_plan", [])
    idx = state.get("agent_index", 0)
    if idx >= len(plan):
        return {"status": "agents_done"}

    agent_name = plan[idx]
    llm = get_chat_model()
    tools = tools_for_agent(agent_name, state["user_id"], rag_search_text)
    system_prompt = AGENT_PROMPTS.get(agent_name, "Help the student using available tools.")

    prior = state.get("agent_outputs", {})
    handoffs = state.get("handoff_chain", [])
    handoff_text = "\n".join(handoffs) or "No prior agents — you are first in the chain."

    user_content = HANDOFF_PROMPT.format(
        agent_name=agent_name,
        query=state["query"],
        profile=json.dumps(state["user_profile"], default=str),
        handoff_context=handoff_text,
        prior_outputs=json.dumps(prior, indent=2),
    )

    react = create_react_agent(llm, tools, state_modifier=system_prompt)
    result = react.invoke(
        {"messages": [HumanMessage(content=user_content)]},
        {"recursion_limit": settings.MAX_REACT_ITERATIONS},
    )
    last = result["messages"][-1]
    content = last.content if hasattr(last, "content") else str(last)

    updated_outputs = {**prior, agent_name: content}
    handoff_entry = f"[{agent_name}] → {content[:500]}{'...' if len(content) > 500 else ''}"

    return {
        "agent_outputs": updated_outputs,
        "agent_index": idx + 1,
        "handoff_chain": handoffs + [handoff_entry],
        "messages": [
            AIMessage(content=f"Handoff from {agent_name}: {content[:300]}..."),
        ],
        "status": "agent_handoff",
    }


def route_after_agent(state: GraphState) -> str:
    """Agent-to-agent handoff loop until all routed specialists have run."""
    if state.get("agent_index", 0) < len(state.get("route_plan", [])):
        return "next_agent"
    return "rag"


def rag_node(state: GraphState) -> dict[str, Any]:
    collections = []
    for agent in state.get("route_plan", []):
        mapping = {
            "college": "colleges",
            "scholarship": "scholarships",
            "exam": "exams",
            "admission": "admissions",
            "course": "colleges",
        }
        if mapping.get(agent):
            collections.append(mapping[agent])
    chunks = get_rag().search_multi(state["query"], list(dict.fromkeys(collections)) or None)
    return {"rag_context": chunks, "status": "rag_done"}


def synthesize_node(state: GraphState) -> dict[str, Any]:
    llm = get_chat_model()
    prompt = SYNTHESIS_PROMPT.format_messages(
        profile=json.dumps(state["user_profile"], default=str),
        query=state["query"],
        agent_outputs=json.dumps(state.get("agent_outputs", {}), indent=2),
        handoff_chain="\n".join(state.get("handoff_chain", [])),
        rag_context="\n".join(f"- {c}" for c in state.get("rag_context", [])),
        human_feedback=state.get("human_feedback") or "none",
    )
    response = llm.invoke(prompt)
    answer = response.content
    confidence = min(
        0.95,
        0.55 + 0.08 * len(state.get("rag_context", [])) + 0.05 * len(state.get("agent_outputs", {})),
    )
    return {
        "draft_answer": answer,
        "final_answer": answer,
        "confidence": confidence,
        "messages": [AIMessage(content=answer)],
        "status": "awaiting_human_review" if settings.HUMAN_IN_THE_LOOP else "completed",
    }


def human_review_node(state: GraphState) -> dict[str, Any]:
    approved = state.get("human_approved")
    if approved is True:
        return {"status": "completed", "final_answer": state.get("draft_answer", state.get("final_answer", ""))}
    if approved is False:
        return {
            "status": "replanning",
            "replan_count": state.get("replan_count", 0) + 1,
            "human_approved": None,
        }
    return {"status": "awaiting_human_review"}


def should_replan(state: GraphState) -> str:
    if state.get("human_approved") is True:
        return "end"
    if state.get("status") == "replanning" and state.get("replan_count", 0) <= settings.MAX_REPLAN_ATTEMPTS:
        return "replan"
    return "end"


def after_synthesize(state: GraphState) -> str:
    if settings.HUMAN_IN_THE_LOOP:
        return "human_review"
    return "end"
