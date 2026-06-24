"use client";

import { useRouter } from "next/navigation";
import { AppLayout } from "../../components/layout/app-layout";
import { PageHeader } from "../../components/layout/page-header";
import { Button } from "../../components/ui/button";
import { ThemeToggle } from "../../providers/theme-provider";
import { useUserStore } from "../../store/userStore";

export default function SettingsPage() {
  const router = useRouter();
  const logout = useUserStore((state) => state.logout);

  const handleLogout = () => {
    logout();
    router.push("/login");
  };

  return (
    <AppLayout title="Settings">
      <PageHeader badge="Account" title="Settings" description="Manage your session and preferences." />
      <div className="max-w-lg space-y-4">
        <div className="flex items-center justify-between rounded-3xl border border-slate-200/80 bg-white p-6 shadow-card">
          <div>
            <p className="font-semibold text-slate-900">Appearance</p>
            <p className="text-sm text-slate-500">Toggle light / dark mode</p>
          </div>
          <ThemeToggle />
        </div>
        <div className="rounded-3xl border border-slate-200/80 bg-white p-6 shadow-card">
          <p className="font-semibold text-slate-900">Profile</p>
          <p className="mt-1 text-sm text-slate-500">Update your academic details</p>
          <Button variant="secondary" className="mt-4" onClick={() => router.push("/profile")}>
            Edit profile
          </Button>
        </div>
        <div className="rounded-3xl border border-red-100 bg-red-50/50 p-6">
          <p className="font-semibold text-slate-900">Sign out</p>
          <p className="mt-1 text-sm text-slate-500">End your current session</p>
          <Button className="mt-4 bg-red-500 hover:from-red-500 hover:to-red-600" onClick={handleLogout}>
            Sign out
          </Button>
        </div>
      </div>
    </AppLayout>
  );
}
