import { apiFetch } from "../../lib/api";
import type { NotificationItem } from "../../types/api";

export async function listNotifications() {
  return apiFetch<NotificationItem[]>("/notifications/");
}

export async function markNotificationRead(id: number) {
  return apiFetch(`/notifications/${id}/read`, { method: "POST" });
}
