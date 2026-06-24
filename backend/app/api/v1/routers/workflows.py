from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.models import User, WorkflowRun
from app.db.session import get_db
from app.services.workflows import run_workflow

router = APIRouter()


class WorkflowRunCreate(BaseModel):
    workflow_name: str
    extra_data: dict | None = Field(default_factory=dict, alias="metadata")


class WorkflowRunResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    workflow_name: str
    status: str
    extra_data: dict | None


@router.get("/", response_model=list[WorkflowRunResponse])
def list_workflows(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(WorkflowRun).filter(WorkflowRun.user_id == current_user.id).order_by(WorkflowRun.id.desc()).all()


@router.post("/execute")
def execute_workflow(
    item: WorkflowRunCreate,
    current_user: User = Depends(get_current_user),
):
    try:
        return run_workflow(item.workflow_name, current_user.id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
