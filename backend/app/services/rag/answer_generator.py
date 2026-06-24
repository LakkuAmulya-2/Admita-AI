from typing import Any

from pydantic import BaseModel


class AnswerResult(BaseModel):
    answer: str
    confidence: float


class AnswerGenerator:
    def generate(self, query: str, context: list[dict[str, Any]]) -> AnswerResult:
        snippets: list[str] = []
        for index, item in enumerate(context[:5], start=1):
            text = (item.get("document") or item.get("text") or "").strip()
            if not text:
                continue
            trimmed = text if len(text) <= 320 else f"{text[:317]}..."
            snippets.append(f"{index}. {trimmed}")

        if not snippets:
            return AnswerResult(
                answer=(
                    f"I could not find strong matches for '{query}' yet. "
                    "Try updating your profile or ingesting more college and scholarship documents."
                ),
                confidence=0.35,
            )

        answer = f"Here is what I found for '{query}':\n\n" + "\n\n".join(snippets)
        confidence = min(0.95, 0.45 + len(snippets) * 0.1)
        return AnswerResult(answer=answer, confidence=confidence)
