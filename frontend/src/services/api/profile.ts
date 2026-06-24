import { apiFetch } from "../../lib/api";

export async function fetchProfile() {
  return apiFetch("/profile/me");
}

export async function updateProfile(payload: {
  board?: string;
  grade?: string;
  stream?: string;
  language?: string;
  preferences?: Record<string, unknown>;
}) {
  return apiFetch("/profile/me", { method: "POST", body: JSON.stringify(payload) });
}
