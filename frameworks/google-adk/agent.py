"""Google Agent Development Kit (ADK). Gemini-first; Claude via the Anthropic model class."""

import asyncio

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from google.adk.agents import Agent  # noqa: E402
from google.adk.models.anthropic_llm import AnthropicLlm  # noqa: E402  (pip install "google-adk[extensions]")
from google.adk.runners import InMemoryRunner  # noqa: E402
from google.genai import types  # noqa: E402

root_agent = Agent(
    name="support",
    model=AnthropicLlm(model=MODEL),     # or a Gemini model name string such as "gemini-flash-latest"
    instruction=SYSTEM_PROMPT,
    tools=[get_order_status, refund_order],
)


async def main() -> None:
    runner = InMemoryRunner(agent=root_agent, app_name="support")
    session = await runner.session_service.create_session(app_name="support", user_id="demo")
    message = types.Content(role="user", parts=[types.Part(text=USER_PROMPT)])
    async for event in runner.run_async(user_id="demo", session_id=session.id, new_message=message):
        if event.is_final_response() and event.content:
            print(event.content.parts[0].text)


if __name__ == "__main__":
    asyncio.run(main())
