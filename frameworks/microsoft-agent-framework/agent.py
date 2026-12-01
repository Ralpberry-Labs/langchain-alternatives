"""Microsoft Agent Framework (successor to AutoGen and Semantic Kernel). Claude via the Anthropic client package."""

import asyncio

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from agent_framework import Agent  # noqa: E402
from agent_framework.anthropic import AnthropicClient  # noqa: E402  (pip install agent-framework-anthropic --pre)

agent = Agent(
    client=AnthropicClient(model=MODEL),   # reads ANTHROPIC_API_KEY
    name="Support",
    instructions=SYSTEM_PROMPT,
    tools=[get_order_status, refund_order],
)


async def main() -> None:
    result = await agent.run(USER_PROMPT)
    print(result.text)


if __name__ == "__main__":
    asyncio.run(main())
