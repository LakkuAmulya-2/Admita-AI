from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.routers import (
    admissions,
    agents,
    analytics,
    auth,
    colleges,
    exams,
    ingestion,
    notifications,
    profile,
    recommendations,
    scholarships,
    workflows,
)
from app.core.config import settings
from app.db.models import Base
from app.db.seed import seed_if_empty
from app.db.session import SessionLocal, engine
from app.services.mcp.router import router as mcp_router
from app.services.workflows.automation import start_workflow_scheduler, stop_workflow_scheduler

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed_if_empty(db)
    start_workflow_scheduler()
    logger.info("Admita AI started — DB: %s", settings.DATABASE_URL.split("://")[0])
    yield
    stop_workflow_scheduler()


app = FastAPI(
    title="Admita AI",
    version="0.2.0",
    description="LangGraph multi-agent education platform with RAG, MCP, and human-in-the-loop.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(profile.router, prefix="/api/v1/profile", tags=["profile"])
app.include_router(recommendations.router, prefix="/api/v1/recommendations", tags=["recommendations"])
app.include_router(colleges.router, prefix="/api/v1/colleges", tags=["colleges"])
app.include_router(scholarships.router, prefix="/api/v1/scholarships", tags=["scholarships"])
app.include_router(exams.router, prefix="/api/v1/exams", tags=["exams"])
app.include_router(admissions.router, prefix="/api/v1/admissions", tags=["admissions"])
app.include_router(notifications.router, prefix="/api/v1/notifications", tags=["notifications"])
app.include_router(workflows.router, prefix="/api/v1/workflows", tags=["workflows"])
app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["analytics"])
app.include_router(ingestion.router, prefix="/api/v1/ingestion", tags=["ingestion"])
app.include_router(agents.router, prefix="/api/v1/agents", tags=["agents"])
app.include_router(mcp_router, prefix="/api/v1/mcp", tags=["mcp"])


@app.get("/health")
def health():
    return {
        "status": "ok",
        "llm_provider": settings.LLM_PROVIDER,
        "human_in_the_loop": settings.HUMAN_IN_THE_LOOP,
        "database": settings.DATABASE_URL.split("://")[0],
    }
