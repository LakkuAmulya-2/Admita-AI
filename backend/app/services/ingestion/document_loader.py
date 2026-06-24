from pathlib import Path
from typing import Any
import re

SUPPORTED_EXTENSIONS = [".json", ".csv", ".txt", ".html"]


def load_doc(path: str) -> dict[str, Any]:
    file = Path(path)
    extension = file.suffix.lower()
    content = file.read_text(encoding="utf-8")
    if extension == ".json":
        import json
        data = json.loads(content)
        if isinstance(data, list):
            return {"documents": data}
        return {"documents": [data]}
    if extension == ".csv":
        import csv
        rows = []
        for row in csv.DictReader(content.splitlines()):
            rows.append({"text": " ".join(row.values()), "metadata": row})
        return {"documents": rows}
    if extension in [".txt", ".html"]:
        return {"documents": [{"text": content, "metadata": {"source": str(file)}}]}
    raise ValueError(f"Unsupported extension: {extension}")


def chunk_text(text: str, chunk_size: int = 800, chunk_overlap: int = 120) -> list[str]:
    tokens = re.split(r"(\s+)", text)
    chunks = []
    current = []
    current_length = 0
    for token in tokens:
        current.append(token)
        current_length += len(token)
        if current_length >= chunk_size:
            chunks.append("".join(current).strip())
            current = []
            current_length = 0
    if current:
        chunks.append("".join(current).strip())
    return chunks


def prepare_documents(raw_documents: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result = []
    for item in raw_documents:
        text = item.get("text", "")
        metadata = item.get("metadata", {})
        for chunk in chunk_text(text):
            result.append({"text": chunk, "metadata": metadata})
    return result
