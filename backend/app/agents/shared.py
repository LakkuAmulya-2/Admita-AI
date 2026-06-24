from typing import Any
from pydantic import BaseModel, Field

class AgentContext(BaseModel):
    user_id: int
    user_profile: dict[str, Any] = Field(default_factory=dict)
    query: str | None = None
    language: str = "english"
    candidate_context: list[dict[str, Any]] = Field(default_factory=list)
    retrieval_steps: list[dict[str, Any]] = Field(default_factory=list)
    recommendations: list[dict[str, Any]] = Field(default_factory=list)
    confidence: float | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)

class AgentResponse(BaseModel):
    agent_name: str
    payload: dict[str, Any] = Field(default_factory=dict)
    confidence: float = 0.0
    status: str = "success"
    logs: list[str] = Field(default_factory=list)
