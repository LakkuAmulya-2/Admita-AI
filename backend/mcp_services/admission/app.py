import os

from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import Column, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./admita.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
Session = sessionmaker(bind=engine)
Base = declarative_base()


class College(Base):
    __tablename__ = "colleges"
    id = Column(Integer, primary_key=True)
    name = Column(String(255))


class Admission(Base):
    __tablename__ = "admissions"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    college_id = Column(Integer, ForeignKey("colleges.id"))
    application_status = Column(String(128))
    deadline = Column(String(64))
    college = relationship("College")


app = FastAPI(title="Admission MCP")


class AdmissionQuery(BaseModel):
    college: str | None = None
    user_id: int | None = None


@app.post("/track")
def track_application(q: AdmissionQuery):
    with Session() as db:
        query = db.query(Admission)
        if q.user_id:
            query = query.filter(Admission.user_id == q.user_id)
        rows = query.all()
        if q.college:
            for row in rows:
                if row.college and q.college.lower() in row.college.name.lower():
                    return {
                        "college": row.college.name,
                        "status": row.application_status,
                        "deadline": row.deadline,
                    }
        if rows:
            row = rows[0]
            return {
                "college": row.college.name if row.college else None,
                "status": row.application_status,
                "deadline": row.deadline,
            }
        return {"error": "No applications found"}
