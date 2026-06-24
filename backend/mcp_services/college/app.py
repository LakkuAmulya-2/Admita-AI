import os

from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import create_engine, or_
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./admita.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
Session = sessionmaker(bind=engine)

# Import models path — lightweight duplicate for MCP container
from sqlalchemy import Column, Integer, String, JSON, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class College(Base):
    __tablename__ = "colleges"
    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    state = Column(String(128))
    city = Column(String(128))
    courses = Column(JSON)
    ranking = Column(String(64))
    fees = Column(String(128))
    extra_data = Column(JSON)


class Scholarship(Base):
    __tablename__ = "scholarships"
    id = Column(Integer, primary_key=True)
    title = Column(String(255))
    provider = Column(String(255))
    eligibility = Column(Text)
    deadline = Column(String(64))


app = FastAPI(title="College MCP")


class CollegeQuery(BaseModel):
    college_name: str | None = None
    query: str | None = None


@app.post("/search")
def search_college(q: CollegeQuery):
    with Session() as db:
        if q.college_name:
            row = db.query(College).filter(College.name.ilike(f"%{q.college_name}%")).first()
            if row:
                return {
                    "id": row.id,
                    "name": row.name,
                    "state": row.state,
                    "city": row.city,
                    "ranking": row.ranking,
                    "fees": row.fees,
                    "courses": row.courses or [],
                }
        return {"error": "College not found"}


@app.post("/list")
def list_colleges(q: CollegeQuery | None = None):
    with Session() as db:
        query = db.query(College)
        if q and q.query:
            pattern = f"%{q.query}%"
            query = query.filter(or_(College.name.ilike(pattern), College.state.ilike(pattern)))
        rows = query.limit(20).all()
        return {
            "colleges": [
                {"id": r.id, "name": r.name, "state": r.state, "ranking": r.ranking}
                for r in rows
            ]
        }
