import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

BACKEND_DIR = Path(__file__).resolve().parents[2]


def get_server_parameters() -> StdioServerParameters:

    return StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.mcp_tools.server"],
        cwd=str(BACKEND_DIR),
    )


async def discover_tools() -> list[str]:

    parameters = get_server_parameters()

    async with (
        stdio_client(parameters) as (
            read_stream,
            write_stream,
        ),
        ClientSession(
            read_stream,
            write_stream,
        ) as session,
    ):
        await session.initialize()

        response = await session.list_tools()

        return [tool.name for tool in response.tools]


async def call_budget_tool(
    arguments: dict,
) -> dict:

    parameters = get_server_parameters()

    async with (
        stdio_client(parameters) as (
            read_stream,
            write_stream,
        ),
        ClientSession(
            read_stream,
            write_stream,
        ) as session,
    ):
        await session.initialize()

        result = await session.call_tool(
            "calculate_travel_budget",
            arguments=arguments,
        )

        if result.isError:
            raise RuntimeError("MCP budget tool failed.")

        structured = getattr(
            result,
            "structuredContent",
            None,
        )

        if isinstance(structured, dict):
            return structured

        for item in result.content:
            if item.type == "text":
                data = json.loads(item.text)

                if isinstance(data, dict):
                    return data

        raise RuntimeError("Invalid MCP tool response.")


def run_budget_tool(
    arguments: dict,
) -> dict:

    return asyncio.run(
        asyncio.wait_for(
            call_budget_tool(arguments),
            timeout=20,
        )
    )
