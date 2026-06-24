from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Email MCP")

class EmailPayload(BaseModel):
    to: str
    subject: str
    body: str

@app.post("/send")
def send_email(p: EmailPayload):
    # In production, integrate with an email provider
    return {"status": "sent", "to": p.to, "subject": p.subject}
