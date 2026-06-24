import { useQuery } from "@tanstack/react-query";
import { listScholarships } from "../services/api/scholarships";

export function useScholarships() {
  return useQuery({
    queryKey: ["scholarships"],
    queryFn: listScholarships,
  });
}
