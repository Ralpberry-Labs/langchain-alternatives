"""CrewAI: a single agent run directly with kickoff() (no Crew or Task needed for one agent)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from crewai import LLM, Agent  # noqa: E402
from crewai.tools import tool  # noqa: E402


@tool("get_order_status")
def get_order_status_tool(order_id: str) -> str:
    """Look up an order by its ID, e.g. A-1001."""
    return get_order_status(order_id)


@tool("refund_order")
def refund_order_tool(order_id: str, reason: str) -> str:
    """Refund an order that has not shipped yet."""
    return refund_order(order_id, reason)


agent = Agent(
    role="Customer support agent",
    goal=SYSTEM_PROMPT,
    backstory="You work for an outdoor gear shop and resolve order questions.",
    tools=[get_order_status_tool, refund_order_tool],
    llm=LLM(model=f"anthropic/{MODEL}", max_tokens=4096),   # requires: pip install "crewai[anthropic]"
)

if __name__ == "__main__":
    print(agent.kickoff(USER_PROMPT).raw)
