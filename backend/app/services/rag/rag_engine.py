from app.services.rag.answer_generator import AnswerGenerator
from app.services.rag.query_planner import QueryPlanner
from app.services.rag.reranker import BGEReranker
from app.services.rag.retrieval import HybridRetriever
from app.services.rag.validator import ContextValidator


class AgenticRAG:
    def __init__(self):
        self.planner = QueryPlanner()
        self.retriever = HybridRetriever()
        self.reranker = BGEReranker()
        self.validator = ContextValidator()
        self.answer_generator = AnswerGenerator()

    def process(self, query: str, collection: str, embedding: list[float], filters: dict | None = None) -> dict:
        plan = self.planner.plan(query)
        if filters:
            plan["filters"] = filters

        raw_results = self.retriever.retrieve(plan, embedding, query, collection)
        reranked = self.reranker.rerank([r.model_dump() for r in raw_results], query=query)
        validated = self.validator.validate([r.model_dump() for r in reranked])
        final_context = [item.model_dump() for item in reranked if item.score > 0]
        answer = self.answer_generator.generate(query, final_context)

        return {
            "plan": plan,
            "raw_results": [r.model_dump() for r in raw_results],
            "reranked": [r.model_dump() for r in reranked],
            "validated": [v.model_dump() for v in validated],
            "answer": answer.answer,
            "confidence": answer.confidence,
        }
