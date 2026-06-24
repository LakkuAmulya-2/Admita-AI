from app.services.rag.answer_generator import AnswerGenerator
from app.services.rag.query_planner import QueryPlanner
from app.services.rag.reranker import BGEReranker


def test_query_planner_detects_scholarship_intent():
    plan = QueryPlanner().plan("Show me scholarships for PCM students")
    assert "search_scholarships" in plan["retrieval_targets"]


def test_reranker_prefers_matching_terms():
    reranked = BGEReranker().rerank(
        [
            {"document": "Generic note about education.", "score": 0.4, "metadata": {}},
            {"document": "Merit scholarship for Tamil Nadu students with PCM stream.", "score": 0.4, "metadata": {}},
        ],
        query="scholarship PCM Tamil Nadu",
    )
    assert "scholarship" in reranked[0].document.lower()


def test_answer_generator_uses_context():
    answer = AnswerGenerator().generate(
        "colleges in Chennai",
        [{"document": "IIT Madras in Chennai offers B.Tech programs with strong placements."}],
    )
    assert "IIT Madras" in answer.answer
    assert answer.confidence > 0.5
