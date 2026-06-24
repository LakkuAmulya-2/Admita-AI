import re
from typing import Any

from pydantic import BaseModel


class RerankerResult(BaseModel):
    document: str
    score: float
    metadata: dict[str, Any]


class BGEReranker:
    def _overlap_score(self, query: str, document: str, base_score: float) -> float:
        query_terms = {term for term in re.findall(r"[a-z0-9]+", query.lower()) if len(term) > 2}
        doc_terms = {term for term in re.findall(r"[a-z0-9]+", document.lower()) if len(term) > 2}
        if not query_terms or not doc_terms:
            return base_score
        overlap = len(query_terms & doc_terms) / len(query_terms)
        return base_score + overlap * 0.25

    def rerank(self, candidates: list[dict[str, Any]], query: str = "") -> list[RerankerResult]:
        ranked = []
        for candidate in candidates:
            document = candidate.get("document", "")
            score = self._overlap_score(query, document, candidate.get("score", 0.0))
            ranked.append(
                RerankerResult(
                    document=document,
                    score=score,
                    metadata=candidate.get("metadata", {}),
                )
            )
        return sorted(ranked, key=lambda item: item.score, reverse=True)
