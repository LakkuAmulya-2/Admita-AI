"use client";

import { ReactNode } from "react";

interface PageHeaderProps {
  badge?: string;
  title: string;
  description?: string;
  children?: ReactNode;
}

export function PageHeader({ badge, title, description, children }: PageHeaderProps) {
  return (
    <section className="mb-8 rounded-3xl border border-slate-200/80 bg-white/80 p-8 shadow-card backdrop-blur">
      {badge ? (
        <p className="mb-2 text-xs font-semibold uppercase tracking-[0.2em] text-indigo-600">{badge}</p>
      ) : null}
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 sm:text-3xl">{title}</h1>
          {description ? <p className="mt-2 text-slate-600">{description}</p> : null}
        </div>
        {children}
      </div>
    </section>
  );
}
