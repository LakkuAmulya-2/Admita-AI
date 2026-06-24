from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.models import Admission, College, User
from app.db.session import get_db

router = APIRouter()


class AdmissionCreate(BaseModel):
    college_id: int
    application_status: str = "pending"
    deadline: str | None = None
    extra_data: dict | None = Field(default_factory=dict, alias="metadata")


class AdmissionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    college_id: int
    application_status: str
    deadline: str | None
    extra_data: dict | None


@router.get("/", response_model=list[AdmissionResponse])
def list_admissions(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Admission).filter(Admission.user_id == current_user.id).all()


@router.post("/", response_model=AdmissionResponse)
def create_admission(
    item: AdmissionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    college = db.query(College).filter(College.id == item.college_id).first()
    if not college:
        raise HTTPException(status_code=404, detail="College not found")

    admission = Admission(
        user_id=current_user.id,
        college_id=item.college_id,
        application_status=item.application_status,
        deadline=item.deadline,
        extra_data=item.extra_data or {},
    )
    db.add(admission)
    db.commit()
    db.refresh(admission)
    return admission
