from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv("./env")

mcp = FastMCP("mcp-init-server")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a - b

if __name__ == "__main__":
    # Use stdio transport when started as a child process by the stdio client.
    # This avoids starting the SSE dev frontend (which requires Node.js/npx).
    transport = "stdio"

    if transport == "stdio":
        print("Starting MCP with stdio transport...")
        mcp.run(transport="stdio")
    elif transport == "sse":
        print("Starting MCP with SSE transport...")
        mcp.run(transport="sse")
