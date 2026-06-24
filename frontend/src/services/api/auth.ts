import { apiFetch } from "../../lib/api";

export async function register(payload: { email: string; password: string; full_name?: string }) {
  return apiFetch("/auth/register", { method: "POST", body: JSON.stringify(payload) });
}

export async function login(payload: { email: string; password: string }) {
  return apiFetch<{ access_token: string; token_type: string }>("/auth/login/json", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export async function fetchCurrentUser() {
  return apiFetch("/auth/me");
}
