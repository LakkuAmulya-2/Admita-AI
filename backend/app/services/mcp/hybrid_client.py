from typing import Any

import httpx

from app.core.config import settings
from app.services.mcp.mcp_client import MCPClient
from app.services.mcp.servers.admission_mcp import AdmissionMCP
from app.services.mcp.servers.college_mcp import CollegeMCP
from app.services.mcp.servers.scholarship_mcp import ScholarshipMCP


class HybridMCPClient(MCPClient):
    """Try remote MCP services first, fall back to in-process handlers."""

    def __init__(self):
        super().__init__()
        self.http = httpx.Client(timeout=8.0)
        self.register("college", CollegeMCP())
        self.register("scholarship", ScholarshipMCP())
        self.register("admission", AdmissionMCP())
        self.remote_urls = {
            "college": settings.MCP_COLLEGE_URL,
            "scholarship": settings.MCP_SCHOLARSHIP_URL,
            "admission": settings.MCP_ADMISSION_URL,
        }
        self.remote_paths = {
            ("college", "search_college"): "/search",
            ("college", "list_colleges"): "/list",
            ("scholarship", "get_scholarship"): "/get",
            ("scholarship", "list_eligible"): "/list",
            ("admission", "track_application"): "/track",
        }

    def call(self, server_name: str, tool: str, payload: dict[str, Any]) -> dict[str, Any]:
        base_url = self.remote_urls.get(server_name)
        path = self.remote_paths.get((server_name, tool))
        if base_url and path:
            try:
                response = self.http.post(f"{base_url.rstrip('/')}{path}", json=payload)
                response.raise_for_status()
                return response.json()
            except Exception:
                pass
        return super().call(server_name, tool, payload)
