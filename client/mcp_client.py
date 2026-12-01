import asyncio
from pathlib import Path
from fastmcp import Client

SERVER_PATH = Path(__file__).resolve().parent.parent / "server" / "learning_server.py"


async def main():
    async with Client(SERVER_PATH) as client:

        # List available tools
        tools = await client.list_tools()

        print("Available tools:")
        for tool in tools:
            print(tool.name)

        # Test search tool
        result = await client.call_tool(
            "search_topics", {"query": "decorators"}
        )
        print("\nSearch result:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())