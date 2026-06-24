import { useQuery } from "@tanstack/react-query";
import { listColleges } from "../services/api/colleges";

export function useColleges() {
  return useQuery({
    queryKey: ["colleges"],
    queryFn: listColleges,
  });
}
