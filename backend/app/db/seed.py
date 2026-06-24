from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.db.models import (
    Admission,
    College,
    Exam,
    Notification,
    Scholarship,
    StudentProfile,
    User,
)
from app.services.embedding_client import EmbeddingClient
from app.services.ingestion.qdrant_ingest import ingest_documents

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def seed_if_empty(db: Session) -> None:
    if db.query(User).count() > 0:
        return

    demo_user = User(
        email="student@admita.ai",
        hashed_password=pwd_context.hash("password123"),
        full_name="Demo Student",
    )
    db.add(demo_user)
    db.flush()

    db.add(
        StudentProfile(
            user_id=demo_user.id,
            board="CBSE",
            grade="12",
            stream="PCM",
            language="english",
            preferences={"goal": "engineering", "states": ["Tamil Nadu", "Telangana"]},
            extra_data={"city": "Chennai"},
        )
    )

    colleges = [
        College(
            name="IIT Madras",
            state="Tamil Nadu",
            city="Chennai",
            courses=["B.Tech Computer Science", "B.Tech Electrical Engineering"],
            ranking="1",
            fees="INR 2.5L/year",
            extra_data={"placements": "95%"},
        ),
        College(
            name="Anna University",
            state="Tamil Nadu",
            city="Chennai",
            courses=["B.E. Computer Science", "B.Tech IT"],
            ranking="23",
            fees="INR 1.8L/year",
            extra_data={"placements": "88%"},
        ),
        College(
            name="NIT Trichy",
            state="Tamil Nadu",
            city="Tiruchirappalli",
            courses=["B.Tech Mechanical", "B.Tech CSE"],
            ranking="9",
            fees="INR 2.1L/year",
            extra_data={"placements": "92%"},
        ),
    ]
    db.add_all(colleges)
    db.flush()

    scholarships = [
        Scholarship(
            title="Merit Scholarship",
            provider="State Education Board",
            eligibility="Top 5% in 12th board exams",
            deadline="2026-08-15",
        ),
        Scholarship(
            title="First Generation Learner Grant",
            provider="National Education Fund",
            eligibility="First graduate in the family",
            deadline="2026-09-01",
        ),
    ]
    db.add_all(scholarships)

    exams = [
        Exam(name="JEE Main", date="2026-04-15", syllabus="Physics, Chemistry, Mathematics"),
        Exam(name="NEET", date="2026-05-05", syllabus="Biology, Physics, Chemistry"),
    ]
    db.add_all(exams)
    db.flush()

    db.add(
        Admission(
            user_id=demo_user.id,
            college_id=colleges[0].id,
            application_status="under review",
            deadline="2026-06-30",
        )
    )
    db.add(
        Admission(
            user_id=demo_user.id,
            college_id=colleges[2].id,
            application_status="documents submitted",
            deadline="2026-07-10",
        )
    )

    db.add(
        Notification(
            user_id=demo_user.id,
            title="Welcome to Admita AI",
            message="Complete your profile to unlock personalized college and scholarship matches.",
            channel="in_app",
        )
    )

    db.commit()
    _seed_qdrant(colleges, scholarships, exams)


def _seed_qdrant(colleges: list[College], scholarships: list[Scholarship], exams: list[Exam]) -> None:
    def embed_text(text: str) -> list[float]:
        try:
            from app.core.llm import get_embeddings

            return get_embeddings().embed_query(text)
        except Exception:
            from app.services.embedding_client import EmbeddingClient

            return EmbeddingClient().embed(text)

    college_docs = [
        {
            "text": f"{college.name} in {college.city}, {college.state}. Courses: {', '.join(college.courses or [])}. Ranking {college.ranking}. Fees {college.fees}.",
            "metadata": {"type": "college", "name": college.name},
            "embedding": embed_text(college.name),
        }
        for college in colleges
    ]
    scholarship_docs = [
        {
            "text": f"{item.title} by {item.provider}. Eligibility: {item.eligibility}. Deadline {item.deadline}.",
            "metadata": {"type": "scholarship", "title": item.title},
            "embedding": embed_text(item.title),
        }
        for item in scholarships
    ]
    exam_docs = [
        {
            "text": f"{item.name} on {item.date}. Syllabus: {item.syllabus}.",
            "metadata": {"type": "exam", "name": item.name},
            "embedding": embed_text(item.name),
        }
        for item in exams
    ]
    try:
        ingest_documents("colleges", college_docs)
        ingest_documents("scholarships", scholarship_docs)
        ingest_documents("exams", exam_docs)
    except Exception:
        # Qdrant may not be running during local setup; relational seed still succeeds.
        pass
