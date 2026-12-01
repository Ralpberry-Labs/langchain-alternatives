"""LlamaIndex FunctionAgent (built on LlamaIndex Workflows)."""

import asyncio

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from llama_index.core.agent.workflow import FunctionAgent  # noqa: E402
from llama_index.llms.anthropic import Anthropic  # noqa: E402

agent = FunctionAgent(
    tools=[get_order_status, refund_order],
    llm=Anthropic(model=MODEL),
    system_prompt=SYSTEM_PROMPT,
)


async def main() -> None:
    response = await agent.run(user_msg=USER_PROMPT)
    print(str(response))


if __name__ == "__main__":
    asyncio.run(main())
