import Link from "next/link";
import { Button } from "../ui/button";
import { ArrowRight } from "lucide-react";

export function LandingCTA() {
  return (
    <section className="relative overflow-hidden rounded-[2.5rem] bg-slate-900 p-10 md:p-14">
      <div className="pointer-events-none absolute inset-0 bg-hero-mesh opacity-60" />
      <div className="relative flex flex-col gap-8 md:flex-row md:items-center md:justify-between">
        <div>
          <p className="text-sm font-semibold uppercase tracking-[0.2em] text-indigo-300">Ready to get started?</p>
          <h2 className="mt-3 max-w-lg text-3xl font-bold text-white sm:text-4xl">
            Launch your personalised education journey today
          </h2>
          <p className="mt-4 max-w-md text-slate-400">
            Join thousands of students using AI to discover colleges, scholarships and exam strategies.
          </p>
        </div>
        <Link href="/signup">
          <Button size="lg" className="shrink-0">
            Start free trial <ArrowRight className="h-5 w-5" />
          </Button>
        </Link>
      </div>
    </section>
  );
}
