from typing import Any

from app.agents.admission.agent import AdmissionAgent
from app.agents.college.agent import CollegeAgent
from app.agents.course.agent import CourseAgent
from app.agents.exam.agent import ExamAgent
from app.agents.ranking.agent import RankingAgent
from app.agents.scholarship.agent import ScholarshipAgent
from app.agents.shared import AgentContext, AgentResponse
from app.agents.validation.agent import ValidationAgent

AGENT_MAP = {
    "college": CollegeAgent(),
    "course": CourseAgent(),
    "scholarship": ScholarshipAgent(),
    "exam": ExamAgent(),
    "admission": AdmissionAgent(),
    "validation": ValidationAgent(),
    "ranking": RankingAgent(),
}


def run_target_agents(context: AgentContext, target_agents: list[str]) -> dict[str, AgentResponse]:
    results: dict[str, AgentResponse] = {}
    for name in target_agents:
        agent = AGENT_MAP.get(name)
        if agent:
            results[name] = agent.execute(context)
    return results


def collections_for_plan(plan: dict[str, Any]) -> list[str]:
    targets = plan.get("retrieval_targets", [])
    mapping = {
        "search_colleges": "colleges",
        "search_scholarships": "scholarships",
        "search_admissions": "admissions",
        "search_exams": "exams",
    }
    collections = [mapping[target] for target in targets if target in mapping]
    return collections or ["colleges", "scholarships"]
