"""LangChain v1 create_agent (runs on LangGraph under the hood)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

from langchain.agents import create_agent  # noqa: E402

agent = create_agent(
    model=f"anthropic:{MODEL}",              # needs the langchain-anthropic package
    tools=[get_order_status, refund_order],  # plain functions: name, docstring and type hints become the schema
    system_prompt=SYSTEM_PROMPT,
)

if __name__ == "__main__":
    result = agent.invoke({"messages": [{"role": "user", "content": USER_PROMPT}]})
    print(result["messages"][-1].content)
