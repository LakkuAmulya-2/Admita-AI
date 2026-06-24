const stats = [
  { label: "Students onboarded", value: "12K+", color: "text-indigo-600" },
  { label: "Scholarships tracked", value: "8.4K", color: "text-violet-600" },
  { label: "Workflows automated", value: "2.1K", color: "text-cyan-600" },
];

export function LandingStats() {
  return (
    <section id="stats" className="py-16">
      <div className="grid gap-6 sm:grid-cols-3">
        {stats.map((item) => (
          <div
            key={item.label}
            className="rounded-3xl border border-slate-200/80 bg-white p-8 text-center shadow-card transition hover:shadow-glow"
          >
            <p className={`text-4xl font-bold ${item.color}`}>{item.value}</p>
            <p className="mt-2 text-sm font-medium text-slate-600">{item.label}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
