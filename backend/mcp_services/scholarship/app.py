import os

from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, Text, create_engine, or_
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./admita.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
Session = sessionmaker(bind=engine)
Base = declarative_base()


class Scholarship(Base):
    __tablename__ = "scholarships"
    id = Column(Integer, primary_key=True)
    title = Column(String(255))
    provider = Column(String(255))
    eligibility = Column(Text)
    deadline = Column(String(64))


app = FastAPI(title="Scholarship MCP")


class ScholarshipQuery(BaseModel):
    scholarship: str | None = None
    query: str | None = None


@app.post("/get")
def get_scholarship(q: ScholarshipQuery):
    with Session() as db:
        if q.scholarship:
            row = db.query(Scholarship).filter(Scholarship.title.ilike(f"%{q.scholarship}%")).first()
            if row:
                return {
                    "id": row.id,
                    "title": row.title,
                    "provider": row.provider,
                    "eligibility": row.eligibility,
                    "deadline": row.deadline,
                }
        return {"error": "Scholarship not found"}


@app.post("/list")
def list_eligible(q: ScholarshipQuery | None = None):
    with Session() as db:
        query = db.query(Scholarship)
        if q and q.query:
            pattern = f"%{q.query}%"
            query = query.filter(or_(Scholarship.title.ilike(pattern), Scholarship.eligibility.ilike(pattern)))
        rows = query.limit(20).all()
        return {
            "eligible_scholarships": [
                {"id": r.id, "title": r.title, "deadline": r.deadline, "provider": r.provider}
                for r in rows
            ]
        }
