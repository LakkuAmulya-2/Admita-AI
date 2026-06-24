"use client";

import { AppLayout } from "../../components/layout/app-layout";
import { PageHeader } from "../../components/layout/page-header";
import { useNotifications } from "../../hooks/useNotifications";
import { Bell } from "lucide-react";

export default function NotificationsPage() {
  const { data, isLoading } = useNotifications();

  return (
    <AppLayout title="Notifications">
      <PageHeader badge="Inbox" title="Notifications" description="Workflow reminders and admission updates." />
      <div className="space-y-4">
        {(data ?? []).map((item) => (
          <div
            key={item.id}
            className="flex gap-4 rounded-3xl border border-slate-200/80 bg-white p-6 shadow-card transition hover:shadow-glow"
          >
            <span className="flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl bg-gradient-to-br from-indigo-500 to-violet-500 text-white">
              <Bell className="h-5 w-5" />
            </span>
            <div>
              <p className="font-bold text-slate-900">{item.title}</p>
              <p className="mt-1 text-slate-600">{item.message}</p>
            </div>
          </div>
        ))}
        {!isLoading && !data?.length ? (
          <p className="py-12 text-center text-slate-500">You are all caught up.</p>
        ) : null}
      </div>
    </AppLayout>
  );
}
