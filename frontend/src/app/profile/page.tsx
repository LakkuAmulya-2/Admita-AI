"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { useForm } from "react-hook-form";
import { AppLayout } from "../../components/layout/app-layout";
import { PageHeader } from "../../components/layout/page-header";
import { Button } from "../../components/ui/button";
import { Input } from "../../components/ui/input";
import { useUpdateProfile } from "../../hooks/useProfile";

interface ProfileForm {
  board: string;
  grade: string;
  stream: string;
  language: string;
}

export default function ProfilePage() {
  const router = useRouter();
  const updateProfile = useUpdateProfile();
  const { register, handleSubmit } = useForm<ProfileForm>();
  const [error, setError] = useState("");

  const onSubmit = async (values: ProfileForm) => {
    try {
      setError("");
      await updateProfile.mutateAsync(values);
      router.push("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not save profile");
    }
  };

  return (
    <AppLayout title="Profile">
      <PageHeader
        badge="Onboarding"
        title="Student profile"
        description="Tell us about your academics so AI can personalise your guidance."
      />
      <div className="max-w-2xl rounded-3xl border border-slate-200/80 bg-white p-8 shadow-card">
        <form onSubmit={handleSubmit(onSubmit)} className="grid gap-6 md:grid-cols-2">
          <Input label="Board" type="text" placeholder="CBSE, ICSE, State..." required {...register("board")} />
          <Input label="Grade" type="text" placeholder="10, 11, 12..." required {...register("grade")} />
          <Input label="Stream" type="text" placeholder="PCM, PCB, Commerce..." required {...register("stream")} />
          <Input label="Language" type="text" placeholder="English, Hindi..." required {...register("language")} />
          {error ? <p className="rounded-xl bg-red-50 px-4 py-3 text-sm text-red-600 md:col-span-2">{error}</p> : null}
          <div className="md:col-span-2">
            <Button type="submit" className="w-full" disabled={updateProfile.isPending}>
              Save &amp; go to dashboard
            </Button>
          </div>
        </form>
      </div>
    </AppLayout>
  );
}
