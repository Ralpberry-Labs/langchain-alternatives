"""OpenAI Agents SDK. Uses OpenAI models by default; here Claude through the LiteLLM extension."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from agents import Agent, Runner, function_tool, set_tracing_disabled  # noqa: E402

set_tracing_disabled(True)  # tracing uploads to OpenAI by default; turn it off when not using an OpenAI key

agent = Agent(
    name="Support",
    instructions=SYSTEM_PROMPT,
    model=f"litellm/anthropic/{MODEL}",          # requires: pip install "openai-agents[litellm]"
    tools=[function_tool(get_order_status), function_tool(refund_order)],
)

if __name__ == "__main__":
    result = Runner.run_sync(agent, USER_PROMPT)
    print(result.final_output)
