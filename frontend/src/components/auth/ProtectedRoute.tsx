"use client";

import { useRouter } from "next/navigation";
import { ReactNode, useEffect } from "react";
import { useUserStore } from "../../store/userStore";

interface ProtectedRouteProps {
  children: ReactNode;
}

export function ProtectedRoute({ children }: ProtectedRouteProps) {
  const router = useRouter();
  const token = useUserStore((state) => state.token);

  useEffect(() => {
    const stored = typeof window !== "undefined" ? window.localStorage.getItem("admita:token") : null;
    if (!token && !stored) {
      router.replace("/login");
    }
  }, [token, router]);

  if (!token && typeof window !== "undefined" && !window.localStorage.getItem("admita:token")) {
    return null;
  }

  return <>{children}</>;
}
