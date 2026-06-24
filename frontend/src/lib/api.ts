import { API_BASE } from "../constants/api";

export async function apiFetch<T = unknown>(path: string, options: RequestInit = {}) {
  const url = `${API_BASE}${path}`;
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...(options.headers as Record<string, string>),
  };

  const token = typeof window !== "undefined" ? window.localStorage.getItem("admita:token") : null;
  if (token) headers.Authorization = `Bearer ${token}`;

  const res = await fetch(url, { ...options, headers });
  const text = await res.text();

  let data: any = null;
  if (text) {
    try {
      data = JSON.parse(text);
    } catch {
      data = { detail: text };
    }
  }

  if (!res.ok) {
    throw new Error(data?.detail || data?.message || res.statusText || "API request failed");
  }
  return data as T;
}
