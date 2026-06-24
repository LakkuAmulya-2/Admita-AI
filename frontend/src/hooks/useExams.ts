import { useQuery } from "@tanstack/react-query";
import { listExams } from "../services/api/exams";

export function useExams() {
  return useQuery({
    queryKey: ["exams"],
    queryFn: listExams,
  });
}
