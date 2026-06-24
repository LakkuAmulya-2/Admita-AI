"use client";

import { Sparkles } from "lucide-react";
import { useRecommendations } from "../../hooks/useRecommendations";

export function RecommendationSummary() {
  const { data } = useRecommendations();
  const latest = data?.[0];

  return (
    <section className="rounded-3xl border border-slate-200/80 bg-gradient-to-br from-indigo-50 via-white to-violet-50 p-8 shadow-card">
      <div className="flex items-start justify-between gap-4">
        <div className="flex items-center gap-3">
          <span className="flex h-12 w-12 items-center justify-center rounded-2xl bg-gradient-to-br from-indigo-500 to-violet-600 text-white shadow-glow">
            <Sparkles className="h-6 w-6" />
          </span>
          <div>
            <p className="text-xs font-semibold uppercase tracking-wider text-indigo-600">AI Guidance</p>
            <h2 className="text-xl font-bold text-slate-900">Your next steps</h2>
          </div>
        </div>
        {latest?.confidence ? (
          <span className="rounded-full bg-emerald-100 px-4 py-1.5 text-sm font-bold text-emerald-700">
            {latest.confidence}% match
          </span>
        ) : null}
      </div>
      <div className="mt-6 rounded-2xl border border-indigo-100 bg-white/80 p-6">
        {latest ? (
          <p className="whitespace-pre-line leading-relaxed text-slate-700">
            {latest.payload?.answer ?? "Run the agent to get advice."}
          </p>
        ) : (
          <p className="text-slate-500">
            Head to <span className="font-semibold text-indigo-600">AI Guidance</span> and ask a question to get your first personalised plan.
          </p>
        )}
      </div>
    </section>
  );
}
