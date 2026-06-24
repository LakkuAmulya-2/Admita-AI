"use client";

import { AppLayout } from "../../components/layout/app-layout";
import { PageHeader } from "../../components/layout/page-header";
import { Card } from "../../components/ui/cards/card";
import { useColleges } from "../../hooks/useColleges";

const accents = ["indigo", "violet", "cyan", "pink"] as const;

export default function CollegesPage() {
  const { data, isLoading } = useColleges();

  return (
    <AppLayout title="Colleges">
      <PageHeader
        badge="Discover"
        title="College matches"
        description="Explore colleges aligned with your profile and career goals."
      />
      <div className="grid gap-6 lg:grid-cols-3">
        {(data ?? []).map((college, i) => (
          <Card
            key={college.id}
            accent={accents[i % accents.length]}
            title={college.name}
            description={`${college.city ?? ""}, ${college.state ?? ""} · Rank ${college.ranking ?? "—"} · ${college.fees ?? "Fees TBD"}`}
          />
        ))}
        {!isLoading && !data?.length ? (
          <p className="col-span-full py-12 text-center text-slate-500">No colleges loaded yet.</p>
        ) : null}
      </div>
    </AppLayout>
  );
}
