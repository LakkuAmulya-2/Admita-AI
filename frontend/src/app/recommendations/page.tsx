"use client";

import { AppLayout } from "../../components/layout/app-layout";
import { PageHeader } from "../../components/layout/page-header";
import { RecommendationList } from "../../features/recommendations/recommendation-list";

export default function RecommendationsPage() {
  return (
    <AppLayout title="AI Guidance">
      <PageHeader
        badge="AI Engine"
        title="AI-powered learning path"
        description="Ask anything about colleges, scholarships, exams or admissions."
      />
      <RecommendationList />
    </AppLayout>
  );
}
