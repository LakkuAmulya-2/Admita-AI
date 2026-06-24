"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  Bell,
  BookOpen,
  GraduationCap,
  Home,
  LogOut,
  Settings,
  Sparkles,
  ClipboardList,
} from "lucide-react";
import { cn } from "../../../lib/utils";
import { useUserStore } from "../../../store/userStore";

const nav = [
  { href: "/dashboard", label: "Dashboard", icon: Home },
  { href: "/recommendations", label: "AI Guidance", icon: Sparkles },
  { href: "/colleges", label: "Colleges", icon: GraduationCap },
  { href: "/scholarships", label: "Scholarships", icon: BookOpen },
  { href: "/exams", label: "Exams", icon: ClipboardList },
  { href: "/admissions", label: "Admissions", icon: GraduationCap },
  { href: "/notifications", label: "Notifications", icon: Bell },
  { href: "/settings", label: "Settings", icon: Settings },
];

export function Sidebar() {
  const pathname = usePathname();
  const logout = useUserStore((s) => s.logout);

  return (
    <aside className="hidden w-72 shrink-0 flex-col xl:flex">
      <div className="sticky top-6 space-y-6 rounded-3xl border border-white/40 bg-white/80 p-6 shadow-card backdrop-blur-xl">
        <div className="flex items-center gap-3 border-b border-slate-100 pb-5">
          <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-indigo-500 to-violet-600 text-white shadow-glow">
            <Sparkles className="h-5 w-5" />
          </span>
          <div>
            <p className="text-xs font-semibold uppercase tracking-wider text-indigo-600">Workspace</p>
            <h2 className="text-lg font-bold text-slate-900">Student Hub</h2>
          </div>
        </div>

        <nav className="space-y-1">
          {nav.map((item) => {
            const active = pathname === item.href;
            return (
              <Link
                key={item.href}
                href={item.href}
                className={cn(
                  "flex items-center gap-3 rounded-2xl px-4 py-3 text-sm font-medium transition",
                  active
                    ? "bg-gradient-to-r from-indigo-500 to-violet-500 text-white shadow-glow"
                    : "text-slate-600 hover:bg-indigo-50 hover:text-indigo-700"
                )}
              >
                <item.icon className="h-5 w-5" />
                {item.label}
              </Link>
            );
          })}
        </nav>

        <button
          type="button"
          onClick={() => {
            logout();
            window.location.href = "/login";
          }}
          className="flex w-full items-center gap-3 rounded-2xl px-4 py-3 text-sm font-medium text-slate-500 transition hover:bg-red-50 hover:text-red-600"
        >
          <LogOut className="h-5 w-5" />
          Sign out
        </button>
      </div>
    </aside>
  );
}
