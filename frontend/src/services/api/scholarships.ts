import { apiFetch } from "../../lib/api";
import type { Scholarship } from "../../types/api";

export async function listScholarships() {
  return apiFetch<Scholarship[]>("/scholarships/");
}
