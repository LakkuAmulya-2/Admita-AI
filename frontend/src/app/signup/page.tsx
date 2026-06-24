"use client";

import { useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useForm } from "react-hook-form";
import { Sparkles } from "lucide-react";
import { Button } from "../../components/ui/button";
import { Input } from "../../components/ui/input";
import { login, register as registerUser } from "../../services/api/auth";
import { useUserStore } from "../../store/userStore";

interface SignupForm {
  fullName: string;
  email: string;
  password: string;
}

export default function SignupPage() {
  const router = useRouter();
  const setToken = useUserStore((state) => state.setToken);
  const setUser = useUserStore((state) => state.setUser);
  const { register, handleSubmit } = useForm<SignupForm>();
  const [error, setError] = useState("");

  const onSubmit = handleSubmit(async (values: SignupForm) => {
    try {
      setError("");
      await registerUser({ email: values.email, password: values.password, full_name: values.fullName });
      const result = await login({ email: values.email, password: values.password });
      setToken(result.access_token);
      setUser({ email: values.email });
      router.push("/profile");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Signup failed. Is the backend running on port 8000?");
    }
  });

  return (
    <div className="flex min-h-screen">
      <div className="hidden w-1/2 flex-col justify-between bg-gradient-to-br from-violet-600 via-fuchsia-500 to-pink-500 p-12 text-white lg:flex">
        <div className="flex items-center gap-3">
          <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-white/20 backdrop-blur">
            <Sparkles className="h-5 w-5" />
          </span>
          <span className="text-2xl font-bold">Admita AI</span>
        </div>
        <div>
          <h1 className="text-4xl font-bold leading-tight">Start your personalised education journey</h1>
          <p className="mt-4 max-w-md text-lg text-white/80">
            Build your profile once — get AI-powered college matches, scholarships and exam plans forever.
          </p>
        </div>
        <p className="text-sm text-white/60">Free for students. No credit card required.</p>
      </div>

      <div className="flex flex-1 items-center justify-center px-6 py-16">
        <div className="w-full max-w-md">
          <div className="rounded-3xl border border-slate-200/80 bg-white/90 p-10 shadow-card backdrop-blur">
            <h2 className="text-2xl font-bold text-slate-900">Create your account</h2>
            <p className="mt-2 text-slate-600">Join Admita AI in under a minute</p>
            <form onSubmit={onSubmit} className="mt-8 space-y-5">
              <Input label="Full name" type="text" placeholder="Your name" required {...register("fullName")} />
              <Input label="Email" type="email" placeholder="you@school.com" required {...register("email")} />
              <Input label="Password" type="password" placeholder="Min 8 characters" required {...register("password")} />
              {error ? (
                <p className="rounded-xl bg-red-50 px-4 py-3 text-sm text-red-600">{error}</p>
              ) : null}
              <Button type="submit" className="w-full">Create account</Button>
            </form>
            <p className="mt-6 text-center text-sm text-slate-600">
              Already have an account?{" "}
              <Link href="/login" className="font-semibold text-indigo-600 hover:text-indigo-700">
                Sign in
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
