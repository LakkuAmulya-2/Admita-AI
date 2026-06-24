from typing import Any

from pydantic import BaseModel


class ValidationResult(BaseModel):
    document: str
    valid: bool
    reason: str | None = None


class ContextValidator:
    def validate(self, items: list[dict[str, Any]]) -> list[ValidationResult]:
        results: list[ValidationResult] = []
        for item in items:
            document = (item.get("document") or "").strip()
            if len(document) < 20:
                results.append(ValidationResult(document=document, valid=False, reason="Too short"))
                continue
            results.append(ValidationResult(document=document, valid=True))
        return results
