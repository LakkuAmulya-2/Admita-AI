from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.models import Exam, User
from app.db.session import get_db

router = APIRouter()


class ExamCreate(BaseModel):
    name: str
    date: str | None = None
    syllabus: str | None = None
    extra_data: dict | None = Field(default_factory=dict, alias="metadata")


class ExamResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    date: str | None
    syllabus: str | None
    extra_data: dict | None


@router.get("/", response_model=list[ExamResponse])
def list_exams(db: Session = Depends(get_db)):
    return db.query(Exam).order_by(Exam.name).all()


@router.post("/", response_model=ExamResponse)
def create_exam(
    item: ExamCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    exam = Exam(
        name=item.name,
        date=item.date,
        syllabus=item.syllabus,
        extra_data=item.extra_data or {},
    )
    db.add(exam)
    db.commit()
    db.refresh(exam)
    return exam
