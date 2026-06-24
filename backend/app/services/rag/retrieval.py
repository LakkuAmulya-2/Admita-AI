from __future__ import annotations

import re
from typing import Any

from pydantic import BaseModel
from qdrant_client import QdrantClient
from qdrant_client.http import models as qmodels

from app.core.config import settings


class RetrievalResult(BaseModel):
    source: str
    document: str
    metadata: dict[str, Any]
    score: float


class HybridRetriever:
    def __init__(self):
        self.client = QdrantClient(url=settings.QDRANT_URL, api_key=settings.QDRANT_API_KEY)

    def vector_search(self, collection: str, query_embedding: list[float], limit: int = 5) -> list[RetrievalResult]:
        try:
            result = self.client.search(collection_name=collection, query_vector=query_embedding, limit=limit)
        except Exception:
            return []
        return [
            RetrievalResult(
                source=f"vector:{collection}",
                document=hit.payload.get("text", ""),
                metadata=hit.payload or {},
                score=hit.score or 0.0,
            )
            for hit in result
        ]

    def keyword_search(self, collection: str, query: str, limit: int = 5) -> list[RetrievalResult]:
        terms = [term for term in re.findall(r"[a-z0-9]+", query.lower()) if len(term) > 2]
        if not terms:
            return []
        try:
            records, _ = self.client.scroll(collection_name=collection, limit=40, with_payload=True)
        except Exception:
            return []

        scored: list[RetrievalResult] = []
        for record in records:
            text = (record.payload or {}).get("text", "")
            lowered = text.lower()
            hits = sum(1 for term in terms if term in lowered)
            if hits == 0:
                continue
            scored.append(
                RetrievalResult(
                    source=f"keyword:{collection}",
                    document=text,
                    metadata=record.payload or {},
                    score=hits / len(terms),
                )
            )
        return sorted(scored, key=lambda item: item.score, reverse=True)[:limit]

    def metadata_search(self, collection: str, filter_query: dict[str, Any], limit: int = 5) -> list[RetrievalResult]:
        try:
            query_filter = qmodels.Filter(
                must=[qmodels.FieldCondition(key=k, match=qmodels.MatchValue(value=v)) for k, v in filter_query.items()]
            )
            result = self.client.scroll(
                collection_name=collection,
                scroll_filter=query_filter,
                limit=limit,
                with_payload=True,
            )[0]
        except Exception:
            return []
        return [
            RetrievalResult(
                source=f"metadata:{collection}",
                document=(hit.payload or {}).get("text", ""),
                metadata=hit.payload or {},
                score=0.5,
            )
            for hit in result
        ]

    def retrieve(self, plan: dict[str, Any], query_embedding: list[float], query: str, collection: str) -> list[RetrievalResult]:
        results: list[RetrievalResult] = []
        results.extend(self.vector_search(collection, query_embedding))
        results.extend(self.keyword_search(collection, query))
        if plan.get("filters"):
            results.extend(self.metadata_search(collection, plan["filters"]))

        deduped: dict[str, RetrievalResult] = {}
        for item in results:
            key = item.document[:120]
            if key not in deduped or item.score > deduped[key].score:
                deduped[key] = item
        return sorted(deduped.values(), key=lambda item: item.score, reverse=True)[:5]
