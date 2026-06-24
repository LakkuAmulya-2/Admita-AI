import { apiFetch } from "../../lib/api";
import type { Exam } from "../../types/api";

export async function listExams() {
  return apiFetch<Exam[]>("/exams/");
}
