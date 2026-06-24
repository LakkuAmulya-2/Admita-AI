import { apiFetch } from "../../lib/api";
import type { College } from "../../types/api";

export async function listColleges() {
  return apiFetch<College[]>("/colleges/");
}
