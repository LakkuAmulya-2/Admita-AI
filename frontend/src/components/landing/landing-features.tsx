import { Bot, Brain, Workflow } from "lucide-react";

const features = [
  {
    icon: Brain,
    title: "Profile-first guidance",
    description: "Capture board, stream, goals and preferences — AI builds a personalised learning path around your profile.",
    gradient: "from-indigo-500 to-violet-500",
    bg: "bg-indigo-50",
  },
  {
    icon: Bot,
    title: "Agentic RAG engine",
    description: "Multi-agent orchestration with hybrid retrieval delivers high-confidence college and scholarship matches.",
    gradient: "from-violet-500 to-fuchsia-500",
    bg: "bg-violet-50",
  },
  {
    icon: Workflow,
    title: "Smart workflows",
    description: "Automated deadline tracking, admission updates, exam reminders and weekly career nudges.",
    gradient: "from-cyan-500 to-blue-500",
    bg: "bg-cyan-50",
  },
];

export function LandingFeatures() {
  return (
    <section id="features" className="py-20">
      <div className="mb-12 text-center">
        <p className="mb-3 text-sm font-semibold uppercase tracking-[0.2em] text-indigo-600">Platform capabilities</p>
        <h2 className="text-3xl font-bold text-slate-900 sm:text-4xl">
          Everything a student needs, <span className="gradient-text">powered by AI</span>
        </h2>
      </div>
      <div className="grid gap-6 lg:grid-cols-3">
        {features.map((feature) => (
          <div
            key={feature.title}
            className="group rounded-3xl border border-slate-200/80 bg-white p-8 shadow-card transition hover:-translate-y-1 hover:shadow-glow"
          >
            <div
              className={`mb-5 inline-flex h-14 w-14 items-center justify-center rounded-2xl bg-gradient-to-br ${feature.gradient} text-white shadow-lg`}
            >
              <feature.icon className="h-7 w-7" />
            </div>
            <h3 className="mb-3 text-xl font-bold text-slate-900">{feature.title}</h3>
            <p className="leading-relaxed text-slate-600">{feature.description}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
