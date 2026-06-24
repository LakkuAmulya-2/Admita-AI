"use client";

import { useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useForm } from "react-hook-form";
import { Sparkles } from "lucide-react";
import { Button } from "../../components/ui/button";
import { Input } from "../../components/ui/input";
import { login } from "../../services/api/auth";
import { useUserStore } from "../../store/userStore";

interface LoginForm {
  email: string;
  password: string;
}

export default function LoginPage() {
  const router = useRouter();
  const setToken = useUserStore((state) => state.setToken);
  const setUser = useUserStore((state) => state.setUser);
  const { register, handleSubmit } = useForm<LoginForm>();
  const [error, setError] = useState("");

  const onSubmit = async (values: LoginForm) => {
    try {
      setError("");
      const result = await login(values);
      setToken(result.access_token);
      setUser({ email: values.email });
      router.push("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Login failed");
    }
  };

  return (
    <div className="flex min-h-screen">
      {/* left panel */}
      <div className="hidden w-1/2 flex-col justify-between bg-gradient-to-br from-indigo-600 via-violet-600 to-cyan-500 p-12 text-white lg:flex">
        <div className="flex items-center gap-3">
          <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-white/20 backdrop-blur">
            <Sparkles className="h-5 w-5" />
          </span>
          <span className="text-2xl font-bold">Admita AI</span>
        </div>
        <div>
          <h1 className="text-4xl font-bold leading-tight">Your AI copilot for college &amp; career success</h1>
          <p className="mt-4 max-w-md text-lg text-white/80">
            Personalized recommendations, scholarship tracking, and exam planning — all in one place.
          </p>
        </div>
        <p className="text-sm text-white/60">Trusted by 12,000+ students across India</p>
      </div>

      {/* right panel */}
      <div className="flex flex-1 items-center justify-center px-6 py-16">
        <div className="w-full max-w-md">
          <div className="mb-8 lg:hidden">
            <span className="gradient-text text-2xl font-bold">Admita AI</span>
          </div>
          <div className="rounded-3xl border border-slate-200/80 bg-white/90 p-10 shadow-card backdrop-blur">
            <h2 className="text-2xl font-bold text-slate-900">Welcome back</h2>
            <p className="mt-2 text-slate-600">Sign in to your student workspace</p>
            <form onSubmit={handleSubmit(onSubmit)} className="mt-8 space-y-5">
              <Input label="Email" type="email" placeholder="you@school.com" required {...register("email")} />
              <Input label="Password" type="password" placeholder="••••••••" required {...register("password")} />
              {error ? (
                <p className="rounded-xl bg-red-50 px-4 py-3 text-sm text-red-600">{error}</p>
              ) : null}
              <Button type="submit" className="w-full">Continue</Button>
            </form>
            <p className="mt-6 text-center text-sm text-slate-600">
              No account?{" "}
              <Link href="/signup" className="font-semibold text-indigo-600 hover:text-indigo-700">
                Sign up free
              </Link>
            </p>
            <p className="mt-4 rounded-xl bg-indigo-50 px-4 py-3 text-center text-xs text-indigo-700">
              Demo: student@admita.ai / password123
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
