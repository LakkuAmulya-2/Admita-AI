from langchain_core.prompts import ChatPromptTemplate
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient

from app.core.config import settings
from app.core.llm import embedding_dimensions, get_embeddings


class LangChainRAG:
    def __init__(self):
        self.embeddings = get_embeddings()
        self.client = QdrantClient(url=settings.QDRANT_URL, api_key=settings.QDRANT_API_KEY)
        self._stores: dict[str, QdrantVectorStore] = {}

    def _store(self, collection: str) -> QdrantVectorStore:
        if collection not in self._stores:
            self._stores[collection] = QdrantVectorStore(
                client=self.client,
                collection_name=collection,
                embedding=self.embeddings,
            )
        return self._stores[collection]

    def search(self, query: str, collection: str = "colleges", k: int = 4) -> list[str]:
        try:
            docs = self._store(collection).similarity_search(query, k=k)
            return [d.page_content for d in docs if d.page_content]
        except Exception:
            return []

    def search_multi(self, query: str, collections: list[str] | None = None) -> list[str]:
        collections = collections or ["colleges", "scholarships", "exams"]
        chunks: list[str] = []
        for coll in collections:
            chunks.extend(self.search(query, coll, k=3))
        return chunks[:10]


_rag: LangChainRAG | None = None


def get_rag() -> LangChainRAG:
    global _rag
    if _rag is None:
        _rag = LangChainRAG()
    return _rag


def rag_search_text(query: str, collection: str = "colleges") -> str:
    import json

    chunks = get_rag().search(query, collection)
    return json.dumps(chunks or ["No vector results — ensure Qdrant is running and data is ingested."])


SYNTHESIS_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are Admita AI, an expert Indian education counsellor. "
            "Synthesize a clear, actionable answer using ONLY the provided context. "
            "Mention specific colleges, scholarships, exams, and deadlines when available. "
            "If context is insufficient, say what the student should do next.",
        ),
        (
            "human",
            "Student profile: {profile}\n\n"
            "Question: {query}\n\n"
            "Agent findings:\n{agent_outputs}\n\n"
            "Agent handoff chain:\n{handoff_chain}\n\n"
            "Retrieved knowledge:\n{rag_context}\n\n"
            "Human feedback (if any): {human_feedback}",
        ),
    ]
)

ROUTING_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a supervisor routing student education queries to specialist agents in execution order. "
            "Agents hand off findings sequentially — order matters. "
            "Return ONLY a JSON array of agent names. Valid: college, scholarship, exam, admission, course. "
            "Example: [\"college\", \"scholarship\", \"exam\"]. "
            "On replan (human rejected prior answer), pick a different agent mix based on feedback.",
        ),
        (
            "human",
            "Profile: {profile}\nQuery: {query}\nPrevious feedback: {feedback}\nReplan attempt: {replan_count}",
        ),
    ]
)

HANDOFF_PROMPT = (
    "You are the {agent_name} specialist in a multi-agent pipeline.\n\n"
    "Student query: {query}\n"
    "Profile: {profile}\n\n"
    "Handoff chain from prior agents:\n{handoff_context}\n\n"
    "Structured prior outputs:\n{prior_outputs}\n\n"
    "Use your tools (ReAct) to gather real data. Summarize findings clearly for the next agent."
)
