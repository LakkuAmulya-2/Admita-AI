"""Shared database queries for MCP tools — no stub data."""

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.db.models import Admission, College, Exam, Scholarship


def search_colleges(db: Session, query: str | None = None, limit: int = 10) -> list[dict]:
    q = db.query(College)
    if query:
        pattern = f"%{query}%"
        q = q.filter(
            or_(
                College.name.ilike(pattern),
                College.state.ilike(pattern),
                College.city.ilike(pattern),
            )
        )
    return [
        {
            "id": c.id,
            "name": c.name,
            "state": c.state,
            "city": c.city,
            "courses": c.courses or [],
            "ranking": c.ranking,
            "fees": c.fees,
        }
        for c in q.order_by(College.name).limit(limit).all()
    ]


def get_college_by_name(db: Session, name: str) -> dict | None:
    college = db.query(College).filter(College.name.ilike(f"%{name}%")).first()
    if not college:
        return None
    return {
        "id": college.id,
        "name": college.name,
        "state": college.state,
        "city": college.city,
        "courses": college.courses or [],
        "ranking": college.ranking,
        "fees": college.fees,
        "extra_data": college.extra_data or {},
    }


def search_scholarships(db: Session, query: str | None = None, limit: int = 10) -> list[dict]:
    q = db.query(Scholarship)
    if query:
        pattern = f"%{query}%"
        q = q.filter(or_(Scholarship.title.ilike(pattern), Scholarship.eligibility.ilike(pattern)))
    return [
        {
            "id": s.id,
            "title": s.title,
            "provider": s.provider,
            "eligibility": s.eligibility,
            "deadline": s.deadline,
        }
        for s in q.order_by(Scholarship.title).limit(limit).all()
    ]


def search_exams(db: Session, query: str | None = None, limit: int = 10) -> list[dict]:
    q = db.query(Exam)
    if query:
        pattern = f"%{query}%"
        q = q.filter(or_(Exam.name.ilike(pattern), Exam.syllabus.ilike(pattern)))
    return [
        {"id": e.id, "name": e.name, "date": e.date, "syllabus": e.syllabus}
        for e in q.order_by(Exam.name).limit(limit).all()
    ]


def user_admissions(db: Session, user_id: int) -> list[dict]:
    rows = db.query(Admission).filter(Admission.user_id == user_id).all()
    return [
        {
            "id": a.id,
            "college": a.college.name if a.college else None,
            "college_id": a.college_id,
            "status": a.application_status,
            "deadline": a.deadline,
        }
        for a in rows
    ]
