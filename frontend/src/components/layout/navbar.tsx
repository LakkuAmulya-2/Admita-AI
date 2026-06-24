"use client";

import Link from "next/link";
import { Button } from "../ui/button";
import { ThemeToggle } from "../../providers/theme-provider";
import { Sparkles } from "lucide-react";

export function Navbar() {
  return (
    <header className="sticky top-0 z-50 border-b border-white/20 bg-white/60 backdrop-blur-xl">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
        <Link href="/" className="flex items-center gap-2.5">
          <span className="flex h-9 w-9 items-center justify-center rounded-xl bg-gradient-to-br from-indigo-500 to-violet-600 text-white shadow-glow">
            <Sparkles className="h-5 w-5" />
          </span>
          <span className="text-xl font-bold tracking-tight">
            <span className="gradient-text">Admita</span>
            <span className="text-slate-800"> AI</span>
          </span>
        </Link>
        <nav className="hidden items-center gap-8 md:flex">
          <Link href="#features" className="text-sm font-medium text-slate-600 transition hover:text-indigo-600">
            Features
          </Link>
          <Link href="#stats" className="text-sm font-medium text-slate-600 transition hover:text-indigo-600">
            Impact
          </Link>
        </nav>
        <div className="flex items-center gap-3">
          <ThemeToggle />
          <Link href="/login" className="hidden text-sm font-medium text-slate-600 hover:text-indigo-600 sm:block">
            Login
          </Link>
          <Link href="/signup">
            <Button size="sm">Get started</Button>
          </Link>
        </div>
      </div>
    </header>
  );
}
