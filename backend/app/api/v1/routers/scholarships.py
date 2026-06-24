from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.models import Scholarship, User
from app.db.session import get_db

router = APIRouter()


class ScholarshipCreate(BaseModel):
    title: str
    provider: str | None = None
    eligibility: str | None = None
    deadline: str | None = None
    extra_data: dict | None = Field(default_factory=dict, alias="metadata")


class ScholarshipResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    provider: str | None
    eligibility: str | None
    deadline: str | None
    extra_data: dict | None


@router.get("/", response_model=list[ScholarshipResponse])
def list_scholarships(db: Session = Depends(get_db)):
    return db.query(Scholarship).order_by(Scholarship.title).all()


@router.post("/", response_model=ScholarshipResponse)
def create_scholarship(
    item: ScholarshipCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    scholarship = Scholarship(
        title=item.title,
        provider=item.provider,
        eligibility=item.eligibility,
        deadline=item.deadline,
        extra_data=item.extra_data or {},
    )
    db.add(scholarship)
    db.commit()
    db.refresh(scholarship)
    return scholarship
