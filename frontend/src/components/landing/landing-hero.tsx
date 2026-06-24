"use client";

import Link from "next/link";
import { ArrowRight, Play } from "lucide-react";
import { Button } from "../ui/button";

export function LandingHero() {
  return (
    <section className="relative overflow-hidden rounded-[2.5rem] border border-white/30 bg-gradient-to-br from-indigo-600 via-violet-600 to-cyan-500 p-10 text-white shadow-glow md:p-16">
      {/* decorative orbs */}
      <div className="pointer-events-none absolute -right-20 -top-20 h-64 w-64 rounded-full bg-white/10 blur-3xl" />
      <div className="pointer-events-none absolute -bottom-16 -left-16 h-48 w-48 rounded-full bg-cyan-400/20 blur-3xl" />

      <div className="relative grid gap-12 lg:grid-cols-[1.2fr_0.8fr] lg:items-center">
        <div>
          <p className="mb-5 inline-flex items-center gap-2 rounded-full border border-white/20 bg-white/10 px-4 py-1.5 text-xs font-semibold uppercase tracking-[0.2em] text-white/90 backdrop-blur">
            <span className="h-2 w-2 animate-pulse rounded-full bg-emerald-400" />
            AI Education Copilot
          </p>
          <h1 className="mb-6 text-4xl font-bold leading-tight tracking-tight sm:text-5xl lg:text-6xl">
            Find your perfect college, scholarship &amp; career path
          </h1>
          <p className="mb-8 max-w-xl text-lg leading-relaxed text-white/85">
            Admita AI combines agentic intelligence, RAG-powered search, and smart workflows to guide Indian students from 10th grade to admission day.
          </p>
          <div className="flex flex-col gap-4 sm:flex-row">
            <Link href="/signup">
              <Button className="w-full bg-white text-indigo-700 shadow-xl hover:bg-white/90 sm:w-auto">
                Start free <ArrowRight className="h-4 w-4" />
              </Button>
            </Link>
            <Link href="/login">
              <Button variant="secondary" className="w-full border-white/30 bg-white/10 text-white hover:bg-white/20 sm:w-auto">
                <Play className="h-4 w-4" /> View demo
              </Button>
            </Link>
          </div>
        </div>

        {/* floating preview card */}
        <div className="animate-float hidden lg:block">
          <div className="rounded-3xl border border-white/20 bg-white/10 p-6 backdrop-blur-xl">
            <p className="mb-4 text-xs font-semibold uppercase tracking-wider text-white/70">Live recommendation</p>
            <div className="space-y-3">
              {[
                { label: "College match", value: "IIT Madras", score: "92%" },
                { label: "Scholarship", value: "Merit Grant", score: "88%" },
                { label: "Exam plan", value: "JEE Main 2026", score: "95%" },
              ].map((item) => (
                <div key={item.label} className="flex items-center justify-between rounded-2xl bg-white/10 px-4 py-3">
                  <div>
                    <p className="text-xs text-white/60">{item.label}</p>
                    <p className="font-semibold">{item.value}</p>
                  </div>
                  <span className="rounded-full bg-emerald-400/20 px-3 py-1 text-sm font-bold text-emerald-300">
                    {item.score}
                  </span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
