from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.models import Recommendation, User
from app.db.session import get_db

router = APIRouter()


class RecommendationCreate(BaseModel):
    payload: dict
    confidence: float | None = None
    source: str | None = None


class RecommendationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    payload: dict
    confidence: str | None
    source: str | None


@router.get("/", response_model=list[RecommendationResponse])
def list_recommendations(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Recommendation).filter(Recommendation.user_id == current_user.id).order_by(Recommendation.id.desc()).all()


@router.post("/", response_model=RecommendationResponse)
def create_recommendation(
    recommendation: RecommendationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rec = Recommendation(
        user_id=current_user.id,
        payload=recommendation.payload,
        confidence=str(recommendation.confidence) if recommendation.confidence is not None else None,
        source=recommendation.source,
    )
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec
