"""Agno: agents with a large built-in toolkit catalog and an optional AgentOS runtime."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from agno.agent import Agent  # noqa: E402
from agno.models.anthropic import Claude  # noqa: E402

agent = Agent(
    model=Claude(id=MODEL),
    tools=[get_order_status, refund_order],
    instructions=SYSTEM_PROMPT,
)

if __name__ == "__main__":
    print(agent.run(USER_PROMPT).content)
