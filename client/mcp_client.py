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

        # Test topic details
        details = await client.call_tool(
            "get_topic_details", {"topic_id": "python-decorators"}
        )

        print("\nTopic details:")
        print(details.data)

        # List available resources
        resources = await client.list_resources()

        print("\nAvailable resources:")
        for resource in resources:
            print(resource.uri)

        # Read topic catalog
        catalog = await client.read_resource("topics://catalog")

        print("\nTopic catalog:")
        for content in catalog:
            print(content.text)

        # Test unknown topic
        invalid = await client.call_tool(
            "get_topic_details", {"topic_id": "unknown-topic"}
        )

        print("\nInvalid topic result:")
        print(invalid.data)

        # Test search with no matches
        no_match = await client.call_tool(
            "search_topics", {"query": "java"}
        )

        print("\nNo matching topics:")
        print(no_match.data)


if __name__ == "__main__":
    asyncio.run(main())