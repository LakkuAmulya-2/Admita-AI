"use client";

import { AppLayout } from "../../components/layout/app-layout";
import { DashboardShell } from "../../components/dashboard/dashboard-shell";

export default function DashboardPage() {
  return (
    <AppLayout>
      <DashboardShell />
    </AppLayout>
  );
}
