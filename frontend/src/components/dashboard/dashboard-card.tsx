interface DashboardCardProps {
  label: string;
  value: string;
  accent?: "indigo" | "violet" | "cyan";
}

const colors = {
  indigo: "from-indigo-500 to-violet-500",
  violet: "from-violet-500 to-fuchsia-500",
  cyan: "from-cyan-500 to-blue-500",
};

export function DashboardCard({ label, value, accent = "indigo" }: DashboardCardProps) {
  return (
    <div className="rounded-3xl border border-slate-200/80 bg-white p-6 shadow-card transition hover:shadow-glow">
      <div className={`mb-4 inline-flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br ${colors[accent]} text-lg font-bold text-white`}>
        {value.replace(/\D/g, "").slice(0, 2) || "—"}
      </div>
      <p className="text-3xl font-bold text-slate-900">{value}</p>
      <p className="mt-1 text-sm font-medium text-slate-500">{label}</p>
    </div>
  );
}
