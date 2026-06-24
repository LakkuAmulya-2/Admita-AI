from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.models import StudentProfile, User
from app.db.session import get_db

router = APIRouter()


class ProfileUpdate(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    board: str | None = None
    grade: str | None = None
    stream: str | None = None
    language: str | None = None
    preferences: dict | None = None
    extra_data: dict | None = Field(None, alias="metadata")


class ProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    board: str | None
    grade: str | None
    stream: str | None
    language: str | None
    preferences: dict | None
    extra_data: dict | None


@router.get("/me", response_model=ProfileResponse)
def get_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile


@router.post("/me", response_model=ProfileResponse)
def update_profile(
    profile_update: ProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    if not profile:
        profile = StudentProfile(user_id=current_user.id)
        db.add(profile)

    for field in ("board", "grade", "stream", "language", "preferences", "extra_data"):
        value = getattr(profile_update, field)
        if value is not None:
            setattr(profile, field, value)

    db.commit()
    db.refresh(profile)
    return profile
