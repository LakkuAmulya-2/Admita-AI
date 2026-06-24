from app.services.mcp.mcp_client import MCPClient
from app.services.mcp.hybrid_client import HybridMCPClient

mcp_client = HybridMCPClient()

__all__ = ["MCPClient", "HybridMCPClient", "mcp_client"]
