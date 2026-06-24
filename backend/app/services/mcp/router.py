from typing import Any

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.core.security import get_current_user
from app.db.models import User
from app.services.mcp import mcp_client
from app.services.mcp.servers.email_mcp import EmailMCP
from app.services.workflows import run_workflow

router = APIRouter()
email = EmailMCP()


class MCPPayload(BaseModel):
    payload: dict[str, Any] = {}


@router.post("/college/search")
def college_search(body: MCPPayload, current_user: User = Depends(get_current_user)):
    return mcp_client.call("college", "search_college", body.payload)


@router.post("/college/list")
def college_list(body: MCPPayload, current_user: User = Depends(get_current_user)):
    return mcp_client.call("college", "list_colleges", body.payload)


@router.post("/scholarship/get")
def scholarship_get(body: MCPPayload, current_user: User = Depends(get_current_user)):
    return mcp_client.call("scholarship", "get_scholarship", body.payload)


@router.post("/scholarship/list")
def scholarship_list(body: MCPPayload, current_user: User = Depends(get_current_user)):
    return mcp_client.call("scholarship", "list_eligible", body.payload)


@router.post("/admission/track")
def admission_track(body: MCPPayload, current_user: User = Depends(get_current_user)):
    return mcp_client.call("admission", "track_application", body.payload)


@router.post("/email/send")
def email_send(body: MCPPayload, current_user: User = Depends(get_current_user)):
    return email.send_email(body.payload)


@router.post("/workflow/execute")
def workflow_execute(body: MCPPayload, current_user: User = Depends(get_current_user)):
    name = body.payload.get("name")
    return run_workflow(name, current_user.id)
