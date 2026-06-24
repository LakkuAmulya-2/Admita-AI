from typing import Any

class MCPClient:
    def __init__(self):
        self.servers: dict[str, Any] = {}

    def register(self, name: str, server: Any) -> None:
        self.servers[name] = server

    def call(self, server_name: str, tool: str, payload: dict[str, Any]) -> dict[str, Any]:
        server = self.servers.get(server_name)
        if not server:
            raise ValueError(f"MCP server {server_name} not registered")
        if not hasattr(server, tool):
            raise ValueError(f"Tool {tool} not found on {server_name}")
        return getattr(server, tool)(payload)
