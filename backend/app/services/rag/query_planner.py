from typing import Any

class QueryPlanner:
    def plan(self, query: str) -> dict[str, Any]:
        strategy = {
            "search_colleges": "colleges" in query.lower() or "college" in query.lower(),
            "search_scholarships": "scholarship" in query.lower() or "scholarships" in query.lower(),
            "search_admissions": "admission" in query.lower() or "admissions" in query.lower(),
            "search_exams": "exam" in query.lower() or "jee" in query.lower() or "neet" in query.lower(),
        }
        plan = {
            "query": query,
            "retrieval_targets": [k for k, enabled in strategy.items() if enabled or not any(strategy.values())],
            "search_mode": "hybrid",
        }
        return plan
