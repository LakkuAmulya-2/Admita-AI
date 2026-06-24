from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.llm import LLMConfigurationError
from app.core.security import get_current_user
from app.db.models import AgentLog, Recommendation, StudentProfile, User
from app.db.session import get_db
from app.graph.runner import resume_agent_graph, run_agent_graph

router = APIRouter()


class AgentRequest(BaseModel):
    query: str
    thread_id: str | None = None


class AgentResumeRequest(BaseModel):
    thread_id: str
    approved: bool
    feedback: str | None = None


class AgentResponse(BaseModel):
    thread_id: str
    status: str
    answer: str
    confidence: float
    agents: dict
    route_plan: list[str]
    handoff_chain: list[str] = []
    needs_review: bool
    draft_answer: str | None = None
    rag_context: list[str] | None = None


def _profile_dict(profile: StudentProfile | None) -> dict:
    if not profile:
        return {}
    return {
        "board": profile.board,
        "grade": profile.grade,
        "stream": profile.stream,
        "language": profile.language,
        "preferences": profile.preferences or {},
    }


@router.post("/execute", response_model=AgentResponse)
def execute_agents(
    req: AgentRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()

    try:
        result = run_agent_graph(current_user.id, req.query, _profile_dict(profile), req.thread_id)
    except LLMConfigurationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Agent graph failed: {exc}") from exc

    if result["status"] != "interrupted":
        _persist_result(db, current_user.id, req.query, result)

    return AgentResponse(
        thread_id=result["thread_id"],
        status=result["status"],
        answer=result["answer"],
        confidence=result["confidence"],
        agents=result["agents"],
        route_plan=result.get("route_plan", []),
        handoff_chain=result.get("handoff_chain", []),
        needs_review=result.get("needs_review", False),
        draft_answer=result.get("draft_answer"),
        rag_context=result.get("rag_context"),
    )


@router.post("/resume", response_model=AgentResponse)
def resume_agents(
    req: AgentResumeRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    try:
        result = resume_agent_graph(req.thread_id, req.approved, req.feedback)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Resume failed: {exc}") from exc

    if result["status"] == "completed" or req.approved:
        _persist_result(db, current_user.id, req.feedback or "resumed", result)

    return AgentResponse(
        thread_id=result["thread_id"],
        status=result["status"],
        answer=result["answer"],
        confidence=result["confidence"],
        agents=result["agents"],
        route_plan=result.get("route_plan", []),
        handoff_chain=result.get("handoff_chain", []),
        needs_review=result.get("needs_review", False),
    )


def _persist_result(db: Session, user_id: int, query: str, result: dict) -> None:
    db.add(
        Recommendation(
            user_id=user_id,
            payload={
                "query": query,
                "answer": result["answer"],
                "agents": result["agents"],
                "route_plan": result.get("route_plan", []),
                "handoff_chain": result.get("handoff_chain", []),
            },
            confidence=str(result.get("confidence", 0)),
            source="langgraph",
        )
    )
    db.add(
        AgentLog(
            agent_name="LangGraphOrchestrator",
            request={"query": query},
            response=result,
            confidence=str(result.get("confidence", 0)),
        )
    )
    db.commit()
