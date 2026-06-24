"use client";

import { useColleges } from "../../hooks/useColleges";
import { useExams } from "../../hooks/useExams";
import { useNotifications } from "../../hooks/useNotifications";
import { useRecommendations } from "../../hooks/useRecommendations";
import { useScholarships } from "../../hooks/useScholarships";
import { DashboardCard } from "./dashboard-card";
import { RecommendationSummary } from "./recommendation-summary";

export function DashboardShell() {
  const colleges = useColleges();
  const scholarships = useScholarships();
  const exams = useExams();
  const recommendations = useRecommendations();
  const notifications = useNotifications();

  const summary = [
    { label: "Colleges matched", value: String(colleges.data?.length ?? 0), accent: "indigo" as const },
    { label: "Scholarships found", value: String(scholarships.data?.length ?? 0), accent: "violet" as const },
    { label: "Upcoming exams", value: String(exams.data?.length ?? 0), accent: "cyan" as const },
  ];

  return (
    <div className="space-y-8">
      <section className="rounded-3xl border border-white/40 bg-gradient-to-r from-indigo-600 via-violet-600 to-cyan-500 p-8 text-white shadow-glow">
        <p className="text-sm font-semibold uppercase tracking-wider text-white/70">Welcome back</p>
        <h1 className="mt-2 text-3xl font-bold">Your student guidance dashboard</h1>
        <p className="mt-2 max-w-lg text-white/80">
          {recommendations.data?.length
            ? `${recommendations.data.length} AI recommendations ready for you`
            : "Complete your profile and run AI guidance to get started"}
        </p>
      </section>

      <div className="grid gap-6 xl:grid-cols-[1.6fr_1fr]">
        <div className="space-y-6">
          <RecommendationSummary />
          <div className="grid gap-6 sm:grid-cols-3">
            {summary.map((item) => (
              <DashboardCard key={item.label} label={item.label} value={item.value} accent={item.accent} />
            ))}
          </div>
        </div>

        <section className="rounded-3xl border border-slate-200/80 bg-white p-6 shadow-card">
          <h2 className="text-lg font-bold text-slate-900">Notifications</h2>
          <div className="mt-4 space-y-3">
            {(notifications.data ?? []).slice(0, 5).map((item) => (
              <div
                key={item.id}
                className="rounded-2xl border border-slate-100 bg-gradient-to-r from-slate-50 to-indigo-50/30 p-4"
              >
                <p className="font-semibold text-slate-900">{item.title}</p>
                <p className="mt-1 text-sm text-slate-600">{item.message}</p>
              </div>
            ))}
            {!notifications.data?.length ? (
              <p className="py-8 text-center text-sm text-slate-400">No notifications yet</p>
            ) : null}
          </div>
        </section>
      </div>
    </div>
  );
}
