"""PydanticAI: typed agents; plain functions become tools."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from pydantic_ai import Agent  # noqa: E402

agent = Agent(
    f"anthropic:{MODEL}",
    instructions=SYSTEM_PROMPT,
    tools=[get_order_status, refund_order],
)

if __name__ == "__main__":
    print(agent.run_sync(USER_PROMPT).output)
