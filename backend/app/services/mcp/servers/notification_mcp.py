from typing import Any

class NotificationMCP:
    def push_notification(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {
            "status": "queued",
            "channel": payload.get("channel", "email"),
            "message": payload.get("message"),
        }
