"""Offline tests: shared task logic, the no-framework baseline (with a fake client), and syntax of every example."""

import ast
import importlib.util
import sys
import types
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))

import support  # noqa: E402


class SharedTaskTests(unittest.TestCase):
    def setUp(self):
        support.reset()

    def test_status(self):
        self.assertIn("has not shipped yet", support.get_order_status("A-1001"))
        self.assertIn("has shipped", support.get_order_status("a-1002"))
        self.assertIn("No order", support.get_order_status("Z-9"))

    def test_refund_rules(self):
        self.assertIn("Refunded $89.00", support.refund_order("A-1001", "changed mind"))
        self.assertIn("already refunded", support.refund_order("A-1001", "again"))
        self.assertIn("already shipped", support.refund_order("A-1002", "late"))
        self.assertEqual(len(support.REFUNDS), 1)

    def test_tool_docstrings_exist(self):  # frameworks build tool descriptions from these
        self.assertTrue(support.get_order_status.__doc__)
        self.assertTrue(support.refund_order.__doc__)


def load_baseline():
    """Import frameworks/plain-python/agent.py with a stub `anthropic` module (no SDK needed)."""
    sys.modules.setdefault("anthropic", types.ModuleType("anthropic"))
    spec = importlib.util.spec_from_file_location("baseline_agent", ROOT / "frameworks/plain-python/agent.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class FakeClient:
    def __init__(self, *responses):
        self.responses, self.calls = list(responses), []
        self.messages = self

    def create(self, **kw):
        self.calls.append({**kw, "messages": list(kw["messages"])})
        return self.responses.pop(0)


def tool_use(id_, name, **inp):
    return NS(type="tool_use", id=id_, name=name, input=inp)


def text(t):
    return NS(type="text", text=t)


class BaselineTests(unittest.TestCase):
    def setUp(self):
        support.reset()
        self.agent = load_baseline()

    def test_full_task(self):
        client = FakeClient(
            NS(content=[tool_use("1", "get_order_status", order_id="A-1001")], stop_reason="tool_use"),
            NS(content=[tool_use("2", "refund_order", order_id="A-1001", reason="changed mind")], stop_reason="tool_use"),
            NS(content=[text("Order A-1001 had not shipped, so I refunded $89.00.")], stop_reason="end_turn"),
        )
        out = self.agent.run(client)
        self.assertIn("refunded", out)
        self.assertEqual(support.REFUNDS[0]["order_id"], "A-1001")
        req = client.calls[0]
        self.assertEqual(req["system"], support.SYSTEM_PROMPT)
        self.assertEqual({t["name"] for t in req["tools"]}, {"get_order_status", "refund_order"})
        first_result = client.calls[1]["messages"][-1]["content"][0]
        self.assertEqual(first_result["tool_use_id"], "1")
        self.assertIn("has not shipped", first_result["content"])

    def test_bad_tool_arguments_become_error_results(self):
        client = FakeClient(
            NS(content=[tool_use("1", "refund_order", order_id="A-1001")], stop_reason="tool_use"),  # missing reason
            NS(content=[text("Sorry, I need a reason.")], stop_reason="end_turn"),
        )
        self.agent.run(client)
        result = client.calls[1]["messages"][-1]["content"][0]
        self.assertTrue(result["is_error"])
        self.assertEqual(support.REFUNDS, [])


class SyntaxTests(unittest.TestCase):
    def test_every_python_example_parses(self):
        files = sorted(ROOT.glob("frameworks/*/agent.py"))
        self.assertGreaterEqual(len(files), 13)
        for f in files:
            with self.subTest(framework=f.parent.name):
                tree = ast.parse(f.read_text())
                names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
                self.assertIn("USER_PROMPT", names, "every example must run the shared prompt")

    def test_every_example_has_requirements(self):
        for d in sorted((ROOT / "frameworks").iterdir()):
            with self.subTest(framework=d.name):
                self.assertTrue((d / "requirements.txt").exists() or (d / "package.json").exists())


if __name__ == "__main__":
    unittest.main()
