from fastapi import FastAPI
from pydantic import BaseModel

from embeddings import embed_text

app = FastAPI(title="Embedding Service")


class EmbedRequest(BaseModel):
    text: str


class EmbedResponse(BaseModel):
    embedding: list[float]
    dimensions: int


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/embed", response_model=EmbedResponse)
def embed(request: EmbedRequest):
    vector = embed_text(request.text or "")
    return {"embedding": vector, "dimensions": len(vector)}
