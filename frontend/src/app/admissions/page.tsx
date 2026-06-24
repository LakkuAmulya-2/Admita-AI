"use client";

import { AppLayout } from "../../components/layout/app-layout";
import { PageHeader } from "../../components/layout/page-header";
import { Card } from "../../components/ui/cards/card";
import { useAdmissions } from "../../hooks/useAdmissions";

export default function AdmissionsPage() {
  const { data, isLoading } = useAdmissions();

  return (
    <AppLayout title="Admissions">
      <PageHeader badge="Track" title="Admission status" description="Monitor application progress and upcoming deadlines." />
      <div className="grid gap-6 lg:grid-cols-2">
        {(data ?? []).map((item, i) => (
          <Card
            key={item.id}
            accent={i % 2 === 0 ? "indigo" : "violet"}
            title={`Application #${item.id}`}
            description={`College ID ${item.college_id} · Status: ${item.application_status} · Deadline ${item.deadline ?? "—"}`}
          />
        ))}
        {!isLoading && !data?.length ? (
          <p className="col-span-full py-12 text-center text-slate-500">No admissions tracked yet.</p>
        ) : null}
      </div>
    </AppLayout>
  );
}
