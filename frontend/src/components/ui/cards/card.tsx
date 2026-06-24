import { ReactNode } from "react";
import { cn } from "../../../lib/utils";

interface CardProps {
  title: string;
  description: string;
  children?: ReactNode;
  accent?: "indigo" | "violet" | "cyan" | "pink";
}

const accents = {
  indigo: "from-indigo-500 to-violet-500",
  violet: "from-violet-500 to-fuchsia-500",
  cyan: "from-cyan-500 to-blue-500",
  pink: "from-pink-500 to-rose-500",
};

export function Card({ title, description, children, accent = "indigo" }: CardProps) {
  return (
    <article className="group rounded-3xl border border-slate-200/80 bg-white p-6 shadow-card transition hover:-translate-y-0.5 hover:shadow-glow">
      <div className={cn("mb-4 h-1 w-12 rounded-full bg-gradient-to-r", accents[accent])} />
      <h3 className="text-lg font-bold text-slate-900">{title}</h3>
      <p className="mt-2 text-sm leading-relaxed text-slate-600">{description}</p>
      {children}
    </article>
  );
}
