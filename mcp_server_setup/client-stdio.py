import asyncio
import nest_asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

nest_asyncio.apply()  # Needed to run interactive python


async def main():
    # Define server parameters
    server_params = StdioServerParameters(
        # Use the project's virtualenv python so the server is launched with
        # the same environment that has the installed packages. Adjust if
        # your venv is located elsewhere.
        command=r"C:\Users\pagarwal\OneDrive - McCain Foods Limited\Desktop\mcp_introductory\.venv\Scripts\python.exe",
        # Run unbuffered so stdout/stderr are delivered immediately to the
        # stdio transport (important for JSONRPC over stdio).
        args=["-u", "server.py"],  # Arguments to the command
    )

    # Connect to the server
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            # Initialize the connection
            await session.initialize()

            # List available tools
            tools_result = await session.list_tools()
            print("Available tools:")
            for tool in tools_result.tools:
                print(f"  - {tool.name}: {tool.description}")

            # Call our calculator tool
            a = int(input("Enter a number: "))
            b = int(input("Enter a number: "))
            result = await session.call_tool("add", arguments={"a": a, "b": b})
            print(f"{a} + {b} = {result.content[0].text}")


if __name__ == "__main__":
    asyncio.run(main())