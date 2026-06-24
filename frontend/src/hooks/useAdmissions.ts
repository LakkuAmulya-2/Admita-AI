import { useQuery } from "@tanstack/react-query";
import { listAdmissions } from "../services/api/admissions";

export function useAdmissions() {
  return useQuery({
    queryKey: ["admissions"],
    queryFn: listAdmissions,
  });
}
