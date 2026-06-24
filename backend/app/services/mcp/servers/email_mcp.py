from typing import Any

class EmailMCP:
    def send_email(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {
            "status": "sent",
            "to": payload.get("to"),
            "subject": payload.get("subject"),
            "body": payload.get("body"),
        }
