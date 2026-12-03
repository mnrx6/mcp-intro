import asyncio
import sys
from pathlib import Path
from dotenv import load_dotenv
from mcp import StdioServerParameters

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

load_dotenv()

BASE_PATH = Path(__file__).resolve().parent.parent
SERVER_PATH = BASE_PATH / "server" / "learning_server.py"
OUTPUT_PATH = BASE_PATH / "output" / "sample_agent_response.md"

# Connect to MCP server
mcp_tools = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command=sys.executable,
            args=[str(SERVER_PATH)]
        )
    ),
    tool_filter=[
        "search_topics",
        "get_topic_details"
    ]
)

# Create the AI agent
agent = Agent(
    name="programming_assistant",
    model=LiteLlm(model="groq/openai/gpt-oss-120b"),
    description="A programming study assistant.",
    instruction="""
    You are a programming study assistant.

    First, use search_topics with a relevant keyword.
    Then, use get_topic_details to retrieve its full information.

    Include the recommended topic, why it is relevant,
    prerequisites, key concepts, practice idea, and common mistakes.

    Use only the information returned by the MCP tools.
    If no topic is found, explain that clearly.
    Keep your answer short and easy to understand.
    """,
    tools=[mcp_tools]
)


async def main():
    session_service = InMemorySessionService()

    runner = Runner(
        agent=agent,
        app_name="learning_app",
        session_service=session_service
    )

    await session_service.create_session(
        app_name="learning_app",
        user_id="student",
        session_id="session_1"
    )

    question = input("Enter your question: ")

    message = types.Content(
        role="user",
        parts=[types.Part(text=question)]
    )

    response = ""

    try:
        async for event in runner.run_async(
            user_id="student",
            session_id="session_1",
            new_message=message
        ):
            for call in event.get_function_calls():
                print(f"Calling tool: {call.name}")

            if event.is_final_response() and event.content:
                response = "".join(
                    part.text or ""
                    for part in event.content.parts
                    if not part.thought
                )

        if response:
            print("\nAgent response:")
            print(response)

            OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
            OUTPUT_PATH.write_text(response, encoding="utf-8")

            print(f"\nResponse saved to: {OUTPUT_PATH}")
        else:
            print("No response was generated.")

    finally:
        await mcp_tools.close()


if __name__ == "__main__":
    asyncio.run(main())