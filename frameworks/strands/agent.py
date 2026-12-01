"""Strands Agents (AWS): model-driven agent loop. Defaults to Amazon Bedrock; here the Anthropic API."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from strands import Agent, tool  # noqa: E402
from strands.models.anthropic import AnthropicModel  # noqa: E402  (pip install "strands-agents[anthropic]")

agent = Agent(
    model=AnthropicModel(model_id=MODEL, max_tokens=4096),
    system_prompt=SYSTEM_PROMPT,
    tools=[tool(get_order_status), tool(refund_order)],
    callback_handler=None,          # silence the default console streaming
)

if __name__ == "__main__":
    print(str(agent(USER_PROMPT)))
