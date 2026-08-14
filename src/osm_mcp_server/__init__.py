import os

from . import server

def main():
    """Main entry point for the package.

    Runs over stdio for local MCP hosts (Claude Desktop, Cursor, etc).
    When a PORT env var is present (e.g. on Railway), runs as a
    streamable-HTTP server bound to that port instead.
    """
    port = os.environ.get("PORT")
    if port:
        server.mcp.settings.host = "0.0.0.0"
        server.mcp.settings.port = int(port)
        server.mcp.settings.transport_security.enable_dns_rebinding_protection = False
        server.mcp.settings.transport_security.allowed_hosts = ["*"]
        server.mcp.settings.transport_security.allowed_origins = ["*"]
        server.mcp.run(transport="streamable-http")
    else:
        server.mcp.run()

# Optionally expose other important items at package level
__all__ = ['main', 'server']