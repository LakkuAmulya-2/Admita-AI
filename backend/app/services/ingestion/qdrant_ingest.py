from typing import Any

from qdrant_client import QdrantClient
from qdrant_client.http import models as qmodels

from app.core.llm import embedding_dimensions
from app.core.config import settings

client = QdrantClient(url=settings.QDRANT_URL, api_key=settings.QDRANT_API_KEY)

COLLECTIONS = ["colleges", "scholarships", "exams", "admissions", "accommodation", "careers"]


def ensure_collection(name: str) -> None:
    existing = {collection.name for collection in client.get_collections().collections}
    if name in existing:
        return
    client.create_collection(
        collection_name=name,
        vectors_config=qmodels.VectorParams(size=embedding_dimensions(), distance=qmodels.Distance.COSINE),
    )


def ingest_documents(collection: str, documents: list[dict[str, Any]]) -> None:
    ensure_collection(collection)
    points = []
    for idx, doc in enumerate(documents):
        embedding = doc.get("embedding")
        if not embedding:
            raise ValueError("Document missing embedding")
        points.append(
            qmodels.PointStruct(
                id=idx + 1,
                vector=embedding,
                payload={"text": doc.get("text", ""), **doc.get("metadata", {})},
            )
        )
    if points:
        client.upsert(collection_name=collection, points=points)
