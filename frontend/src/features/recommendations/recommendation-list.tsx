"use client";

import { useState } from "react";
import { Card } from "../../components/ui/cards/card";
import { Button } from "../../components/ui/button";
import { useRecommendations } from "../../hooks/useRecommendations";
import { executeAgent, resumeAgent, type AgentResult } from "../../services/api/recommendations";
import { Sparkles, ThumbsDown, ThumbsUp } from "lucide-react";

export function RecommendationList() {
  const { data, refetch, isLoading } = useRecommendations();
  const [query, setQuery] = useState("Which colleges and scholarships fit a PCM student in Tamil Nadu?");
  const [running, setRunning] = useState(false);
  const [error, setError] = useState("");
  const [pending, setPending] = useState<AgentResult | null>(null);
  const [feedback, setFeedback] = useState("");

  const runAgent = async () => {
    try {
      setRunning(true);
      setError("");
      setPending(null);
      const result = await executeAgent(query);
      if (result.needs_review) {
        setPending(result);
      } else {
        await refetch();
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Agent run failed");
    } finally {
      setRunning(false);
    }
  };

  const handleReview = async (approved: boolean) => {
    if (!pending) return;
    try {
      setRunning(true);
      setError("");
      await resumeAgent(pending.thread_id, approved, approved ? undefined : feedback);
      setPending(null);
      setFeedback("");
      await refetch();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Review failed");
    } finally {
      setRunning(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="rounded-3xl border border-indigo-200/60 bg-gradient-to-br from-indigo-50 to-violet-50 p-6 shadow-card">
        <div className="mb-4 flex items-center gap-2">
          <Sparkles className="h-5 w-5 text-indigo-600" />
          <p className="font-semibold text-indigo-900">Ask Admita AI (LangGraph multi-agent)</p>
        </div>
        <textarea
          className="w-full resize-none rounded-2xl border border-indigo-200/50 bg-white p-4 text-slate-900 shadow-sm outline-none transition focus:border-indigo-400 focus:ring-4 focus:ring-indigo-500/10"
          rows={3}
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
        {error ? <p className="mt-3 rounded-xl bg-red-50 px-4 py-3 text-sm text-red-600">{error}</p> : null}
        <Button className="mt-4" onClick={runAgent} disabled={running}>
          {running ? "Agents working..." : "Run AI guidance"}
        </Button>
      </div>

      {pending ? (
        <div className="rounded-3xl border-2 border-amber-300 bg-amber-50 p-6 shadow-card">
          <p className="text-sm font-semibold uppercase tracking-wider text-amber-700">Human review required</p>
          <p className="mt-3 whitespace-pre-line text-slate-800">{pending.draft_answer || pending.answer}</p>
          <p className="mt-2 text-xs text-slate-500">
            Agents: {pending.route_plan?.join(" → ") || "—"} · Confidence: {pending.confidence}
          </p>
          {pending.handoff_chain?.length ? (
            <details className="mt-3 text-xs text-slate-600">
              <summary className="cursor-pointer font-medium">Agent handoff chain</summary>
              <ul className="mt-2 list-disc space-y-1 pl-4">
                {pending.handoff_chain.map((h, i) => (
                  <li key={i}>{h}</li>
                ))}
              </ul>
            </details>
          ) : null}
          <textarea
            className="mt-4 w-full rounded-xl border border-amber-200 bg-white p-3 text-sm"
            rows={2}
            placeholder="Optional feedback if rejecting..."
            value={feedback}
            onChange={(e) => setFeedback(e.target.value)}
          />
          <div className="mt-4 flex gap-3">
            <Button onClick={() => handleReview(true)} disabled={running} className="gap-2">
              <ThumbsUp className="h-4 w-4" /> Approve
            </Button>
            <Button variant="secondary" onClick={() => handleReview(false)} disabled={running} className="gap-2">
              <ThumbsDown className="h-4 w-4" /> Reject &amp; replan
            </Button>
          </div>
        </div>
      ) : null}

      <div className="grid gap-6 sm:grid-cols-2 xl:grid-cols-3">
        {(data ?? []).map((item, i) => (
          <Card
            key={item.id}
            accent={(["indigo", "violet", "cyan"] as const)[i % 3]}
            title={item.payload?.query ?? "Recommendation"}
            description={item.payload?.answer ?? "No answer recorded"}
          >
            <div className="mt-4 flex items-center justify-between border-t border-slate-100 pt-4 text-sm">
              <span className="text-slate-500">Confidence</span>
              <span className="rounded-full bg-emerald-100 px-3 py-0.5 font-bold text-emerald-700">
                {item.confidence ?? "—"}
              </span>
            </div>
          </Card>
        ))}
        {!isLoading && !data?.length ? (
          <p className="col-span-full py-8 text-center text-slate-500">No recommendations yet. Ask a question above.</p>
        ) : null}
      </div>
    </div>
  );
}
