from typing import Any

from app.services.embedding_client import EmbeddingClient
from app.services.ingestion.document_loader import load_doc, prepare_documents
from app.services.ingestion.qdrant_ingest import ingest_documents


class IngestionPipeline:
    def __init__(self, embedding_client: EmbeddingClient):
        self.embedding_client = embedding_client

    def ingest(
        self,
        path: str | None,
        collection: str,
        documents: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        if documents:
            prepared = prepare_documents(documents)
        elif path:
            source = load_doc(path)
            prepared = prepare_documents(source["documents"])
        else:
            raise ValueError("Either path or documents must be provided")

        enriched = []
        for doc in prepared:
            embedding = self.embedding_client.embed(doc["text"])
            enriched.append({"text": doc["text"], "metadata": doc["metadata"], "embedding": embedding})

        ingest_documents(collection, enriched)
        return {"collection": collection, "documents": len(enriched)}
