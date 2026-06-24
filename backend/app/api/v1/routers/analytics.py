from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.models import AgentLog, Recommendation, User, WorkflowRun
from app.db.session import get_db

router = APIRouter()


@router.get("/summary")
def analytics_summary(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    recommendations = db.query(Recommendation).filter(Recommendation.user_id == current_user.id).count()
    workflow_runs = db.query(WorkflowRun).filter(WorkflowRun.user_id == current_user.id).count()
    agent_logs = db.query(AgentLog).order_by(AgentLog.id.desc()).limit(20).all()
    return {
        "recommendations_count": recommendations,
        "workflow_runs": workflow_runs,
        "recent_agent_logs": [
            {
                "agent_name": log.agent_name,
                "status": log.status,
                "confidence": log.confidence,
                "created_at": log.created_at,
            }
            for log in agent_logs
        ],
    }
