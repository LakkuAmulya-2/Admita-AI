from app.core.llm import embedding_dimensions, get_embeddings


class EmbeddingClient:
    def __init__(self, base_url: str | None = None):
        self._embeddings = None
        self.dim = embedding_dimensions()

    def _get(self):
        if self._embeddings is None:
            self._embeddings = get_embeddings()
        return self._embeddings

    def embed(self, text: str) -> list[float]:
        try:
            return self._get().embed_query(text or "")
        except Exception:
            from app.services.embeddings import embed_text

            return embed_text(text or "", self.dim)
