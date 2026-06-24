import { useQuery } from "@tanstack/react-query";
import { listNotifications } from "../services/api/notifications";

export function useNotifications() {
  return useQuery({
    queryKey: ["notifications"],
    queryFn: listNotifications,
  });
}
