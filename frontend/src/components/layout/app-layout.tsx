"use client";

import { ReactNode } from "react";
import { ProtectedRoute } from "../auth/ProtectedRoute";
import { Sidebar } from "../layout/sidebar/sidebar";
import { Sparkles } from "lucide-react";
import Link from "next/link";

export function AppLayout({ children, title }: { children: ReactNode; title?: string }) {
  return (
    <ProtectedRoute>
      <div className="min-h-screen">
        {/* mobile top bar */}
        <header className="sticky top-0 z-40 border-b border-white/20 bg-white/70 px-6 py-4 backdrop-blur-xl xl:hidden">
          <div className="flex items-center justify-between">
            <Link href="/dashboard" className="flex items-center gap-2">
              <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-gradient-to-br from-indigo-500 to-violet-600 text-white">
                <Sparkles className="h-4 w-4" />
              </span>
              <span className="font-bold gradient-text">Admita AI</span>
            </Link>
            {title ? <span className="text-sm font-medium text-slate-600">{title}</span> : null}
          </div>
        </header>

        <div className="mx-auto flex max-w-7xl gap-8 px-6 py-8 lg:px-8">
          <Sidebar />
          <div className="min-w-0 flex-1">{children}</div>
        </div>
      </div>
    </ProtectedRoute>
  );
}
