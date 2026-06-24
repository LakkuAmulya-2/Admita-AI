import { apiFetch } from "../../lib/api";
import type { Admission } from "../../types/api";

export async function listAdmissions() {
  return apiFetch<Admission[]>("/admissions/");
}
