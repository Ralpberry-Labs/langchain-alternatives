"""DSPy ReAct: the agent is a module defined by a signature; prompts can later be optimized against a metric."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "shared"))
from support import MODEL, SYSTEM_PROMPT, USER_PROMPT, get_order_status, refund_order  # noqa: E402

import dspy  # noqa: E402

dspy.configure(lm=dspy.LM(f"anthropic/{MODEL}"))


class SupportRequest(dspy.Signature):
    __doc__ = SYSTEM_PROMPT

    request: str = dspy.InputField()
    reply: str = dspy.OutputField()


agent = dspy.ReAct(SupportRequest, tools=[get_order_status, refund_order], max_iters=8)

if __name__ == "__main__":
    print(agent(request=USER_PROMPT).reply)
