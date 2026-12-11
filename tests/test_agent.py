import unittest

from src.agent import (
    create_options,
    governance_hook,
    ALLOWED_TOOLS
)

from src.subagents import get_subagents


class TestAgentConfiguration(unittest.TestCase):

    def test_order_tool_registered(self):

        self.assertIn(
            "mcp__logistics__lookup_order",
            ALLOWED_TOOLS
        )

    def test_tracking_tool_registered(self):

        self.assertIn(
            "mcp__logistics__track_shipment",
            ALLOWED_TOOLS
        )

    def test_refund_execution_disabled(self):

        self.assertNotIn(
            "mcp__logistics__process_refund",
            ALLOWED_TOOLS
        )

    def test_order_specialist(self):

        self.assertIn(
            "order-specialist",
            get_subagents()
        )

    def test_refund_specialist(self):

        self.assertIn(
            "refund-specialist",
            get_subagents()
        )

    def test_budget_configuration(self):

        options = create_options()

        self.assertEqual(
            options.max_budget_usd,
            0.25
        )

    def test_turn_limit(self):

        options = create_options()

        self.assertEqual(
            options.max_turns,
            10
        )

    def test_governance_hook_registered(self):

        options = create_options()

        self.assertIn(
            "PreToolUse",
            options.hooks
        )


class TestToolPermissions(
    unittest.IsolatedAsyncioTestCase
):

    async def test_authorized_tool(self):

        result = await governance_hook(
            {
                "tool_name":
                "mcp__logistics__lookup_order"
            },
            None,
            {}
        )

        self.assertEqual(result, {})

    async def test_unauthorized_tool(self):

        result = await governance_hook(
            {"tool_name": "Bash"},
            None,
            {}
        )

        self.assertEqual(
            result["hookSpecificOutput"]
                  ["permissionDecision"],
            "deny"
        )

    async def test_refund_tool_blocked(self):

        result = await governance_hook(
            {
                "tool_name":
                "mcp__logistics__process_refund"
            },
            None,
            {}
        )

        self.assertEqual(
            result["hookSpecificOutput"]
                  ["permissionDecision"],
            "deny"
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)
