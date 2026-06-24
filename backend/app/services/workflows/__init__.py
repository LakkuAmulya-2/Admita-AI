from app.services.workflows.engines.scholarship_deadline import ScholarshipDeadlineTracker
from app.services.workflows.engines.admission_tracker import AdmissionTracker
from app.services.workflows.engines.exam_reminder import ExamReminder
from app.services.workflows.engines.weekly_guidance import WeeklyGuidance

workflow_registry = {
    "scholarship_deadline_tracker": ScholarshipDeadlineTracker(),
    "admission_tracker": AdmissionTracker(),
    "exam_reminder": ExamReminder(),
    "weekly_guidance": WeeklyGuidance(),
}

def run_workflow(name: str, user_id: int) -> dict[str, any]:
    workflow = workflow_registry.get(name)
    if not workflow:
        raise ValueError("Workflow not found")
    return workflow.run(user_id)
