from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any

app = FastAPI(title="Notification MCP")

class NotificationPayload(BaseModel):
    channel: str
    message: str

@app.post("/push")
def push_notification(p: NotificationPayload):
    return {"status": "queued", "channel": p.channel, "message": p.message}
