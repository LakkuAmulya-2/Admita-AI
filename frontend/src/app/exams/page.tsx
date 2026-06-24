"use client";

import { AppLayout } from "../../components/layout/app-layout";
import { PageHeader } from "../../components/layout/page-header";
import { Card } from "../../components/ui/cards/card";
import { useExams } from "../../hooks/useExams";

export default function ExamsPage() {
  const { data, isLoading } = useExams();

  return (
    <AppLayout title="Exams">
      <PageHeader badge="Prepare" title="Entrance exams" description="Upcoming exams and syllabus notes for your stream." />
      <div className="grid gap-6 lg:grid-cols-3">
        {(data ?? []).map((item, i) => (
          <Card key={item.id} accent={i % 2 === 0 ? "cyan" : "indigo"} title={item.name} description={`Date ${item.date ?? "—"}. ${item.syllabus ?? ""}`} />
        ))}
        {!isLoading && !data?.length ? (
          <p className="col-span-full py-12 text-center text-slate-500">No exams loaded yet.</p>
        ) : null}
      </div>
    </AppLayout>
  );
}
