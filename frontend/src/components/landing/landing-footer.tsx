import { Sparkles } from "lucide-react";

export function LandingFooter() {
  return (
    <footer className="mt-12 rounded-3xl border border-slate-200/80 bg-white/80 p-10 backdrop-blur">
      <div className="flex flex-col gap-6 sm:flex-row sm:items-center sm:justify-between">
        <div className="flex items-center gap-2">
          <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-gradient-to-br from-indigo-500 to-violet-600 text-white">
            <Sparkles className="h-4 w-4" />
          </span>
          <p className="text-sm text-slate-600">© 2026 Admita AI. Built for Indian students.</p>
        </div>
        <div className="flex flex-wrap gap-6 text-sm font-medium text-slate-500">
          <a href="#" className="transition hover:text-indigo-600">Privacy</a>
          <a href="#" className="transition hover:text-indigo-600">Terms</a>
          <a href="#" className="transition hover:text-indigo-600">Contact</a>
        </div>
      </div>
    </footer>
  );
}
