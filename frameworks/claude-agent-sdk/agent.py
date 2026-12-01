"""Claude Agent SDK: the Claude Code agent harness as a library. Custom tools run as an in-process MCP server."""

import asyncio
from typing import Any

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from claude_agent_sdk import ClaudeAgentOptions, ResultMessage, create_sdk_mcp_server, query, tool  # noqa: E402


@tool("get_order_status", "Look up an order by its ID", {"order_id": str})
async def get_order_status_tool(args: dict[str, Any]) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": get_order_status(args["order_id"])}]}


@tool("refund_order", "Refund an order that has not shipped", {"order_id": str, "reason": str})
async def refund_order_tool(args: dict[str, Any]) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": refund_order(args["order_id"], args["reason"])}]}


support_server = create_sdk_mcp_server(name="support", version="1.0.0", tools=[get_order_status_tool, refund_order_tool])

options = ClaudeAgentOptions(
    system_prompt=SYSTEM_PROMPT,
    mcp_servers={"support": support_server},
    allowed_tools=["mcp__support__get_order_status", "mcp__support__refund_order"],  # auto-approve only these
)


async def main() -> None:
    async for message in query(prompt=USER_PROMPT, options=options):
        if isinstance(message, ResultMessage) and message.subtype == "success":
            print(message.result)


if __name__ == "__main__":
    asyncio.run(main())
