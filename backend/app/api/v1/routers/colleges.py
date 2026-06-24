from fastapi import APIRouter, Depends
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.core.cache import cache_delete, cache_get, cache_set
from app.core.security import get_current_user
from app.db.models import College, User
from app.db.session import get_db

router = APIRouter()


class CollegeCreate(BaseModel):
    name: str
    state: str | None = None
    city: str | None = None
    courses: list[str] | None = []
    ranking: str | None = None
    fees: str | None = None
    extra_data: dict | None = Field(default_factory=dict, alias="metadata")


class CollegeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    state: str | None
    city: str | None
    courses: list | None
    ranking: str | None
    fees: str | None
    extra_data: dict | None


@router.get("/", response_model=list[CollegeResponse])
def list_colleges(db: Session = Depends(get_db)):
    cached = cache_get("colleges:list")
    if cached:
        return cached
    colleges = db.query(College).order_by(College.name).all()
    payload = [CollegeResponse.model_validate(item).model_dump() for item in colleges]
    cache_set("colleges:list", payload)
    return colleges


@router.post("/", response_model=CollegeResponse)
def create_college(
    college: CollegeCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    item = College(
        name=college.name,
        state=college.state,
        city=college.city,
        courses=college.courses or [],
        ranking=college.ranking,
        fees=college.fees,
        extra_data=college.extra_data or {},
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    cache_delete("colleges:list")
    return item
