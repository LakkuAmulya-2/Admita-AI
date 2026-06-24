import { apiFetch } from "../../lib/api";

export async function getRecommendations() {
  return apiFetch("/recommendations/");
}

export interface AgentResult {
  thread_id: string;
  status: string;
  answer: string;
  confidence: number;
  agents: Record<string, unknown>;
  route_plan: string[];
  handoff_chain?: string[];
  needs_review: boolean;
  draft_answer?: string;
  rag_context?: string[];
}

export async function executeAgent(query: string) {
  return apiFetch<AgentResult>("/agents/execute", {
    method: "POST",
    body: JSON.stringify({ query }),
  });
}

export async function resumeAgent(threadId: string, approved: boolean, feedback?: string) {
  return apiFetch<AgentResult>("/agents/resume", {
    method: "POST",
    body: JSON.stringify({ thread_id: threadId, approved, feedback }),
  });
}
