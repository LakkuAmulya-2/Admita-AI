from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.core.security import get_current_user
from app.db.models import User
from app.services.embedding_client import EmbeddingClient
from app.services.ingestion.pipeline import IngestionPipeline

router = APIRouter()


class DocumentEntry(BaseModel):
    text: str
    metadata: dict[str, Any] = {}


class IngestionRequest(BaseModel):
    collection: str
    path: str | None = None
    documents: list[DocumentEntry] | None = None


@router.post("/")
def ingest(
    request: IngestionRequest,
    current_user: User = Depends(get_current_user),
):
    if not request.documents and not request.path:
        raise HTTPException(status_code=400, detail="Either path or documents must be provided")

    pipeline = IngestionPipeline(EmbeddingClient())
    try:
        return pipeline.ingest(
            request.path,
            request.collection,
            documents=[doc.model_dump() for doc in request.documents] if request.documents else None,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
