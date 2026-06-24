"use client";

import { AppLayout } from "../../components/layout/app-layout";
import { PageHeader } from "../../components/layout/page-header";
import { Card } from "../../components/ui/cards/card";
import { useScholarships } from "../../hooks/useScholarships";

const accents = ["violet", "pink", "indigo", "cyan"] as const;

export default function ScholarshipsPage() {
  const { data, isLoading } = useScholarships();

  return (
    <AppLayout title="Scholarships">
      <PageHeader badge="Funding" title="Scholarships" description="Track deadlines and eligibility for funding opportunities." />
      <div className="grid gap-6 lg:grid-cols-3">
        {(data ?? []).map((item, i) => (
          <Card
            key={item.id}
            accent={accents[i % accents.length]}
            title={item.title}
            description={`${item.provider ?? "Provider TBD"} · Deadline ${item.deadline ?? "—"}. ${item.eligibility ?? ""}`}
          />
        ))}
        {!isLoading && !data?.length ? (
          <p className="col-span-full py-12 text-center text-slate-500">No scholarships loaded yet.</p>
        ) : null}
      </div>
    </AppLayout>
  );
}
