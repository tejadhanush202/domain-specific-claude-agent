import unittest

from src.governance import (
    Governance,
    check_refund_permission,
    MAX_TOOL_CALLS,
    MAX_BUDGET_USD
)


class TestGovernance(unittest.TestCase):

    def test_small_refund(self):

        self.assertEqual(
            check_refund_permission(20),
            "AUTO_APPROVED_SIMULATION"
        )

    def test_human_approval(self):

        self.assertEqual(
            check_refund_permission(35),
            "HUMAN_APPROVAL_REQUIRED"
        )

    def test_excessive_refund(self):

        self.assertEqual(
            check_refund_permission(75),
            "DENIED_LIMIT_EXCEEDED"
        )

    def test_negative_refund(self):

        self.assertEqual(
            check_refund_permission(-10),
            "DENIED_INVALID_AMOUNT"
        )

    def test_zero_refund(self):

        self.assertEqual(
            check_refund_permission(0),
            "DENIED_INVALID_AMOUNT"
        )

    def test_invalid_refund(self):

        self.assertEqual(
            check_refund_permission("invalid"),
            "DENIED_INVALID_AMOUNT"
        )

    def test_auto_approval_boundary(self):

        self.assertEqual(
            check_refund_permission(25),
            "AUTO_APPROVED_SIMULATION"
        )

    def test_maximum_refund_boundary(self):

        self.assertEqual(
            check_refund_permission(50),
            "HUMAN_APPROVAL_REQUIRED"
        )

    def test_infinite_refund(self):

        self.assertEqual(
            check_refund_permission(float("inf")),
            "DENIED_INVALID_AMOUNT"
        )

    def test_nan_refund(self):

        self.assertEqual(
            check_refund_permission(float("nan")),
            "DENIED_INVALID_AMOUNT"
        )

    def test_budget_available(self):

        governance = Governance()

        self.assertTrue(
            governance.record_cost(0.05)
        )

    def test_budget_exceeded(self):

        governance = Governance()

        self.assertFalse(
            governance.record_cost(
                MAX_BUDGET_USD + 0.01
            )
        )

    def test_tool_call_allowed(self):

        governance = Governance()

        self.assertTrue(
            governance.allow_tool_call()
        )

    def test_tool_call_limit(self):

        governance = Governance()

        for _ in range(MAX_TOOL_CALLS):

            self.assertTrue(
                governance.allow_tool_call()
            )

        self.assertFalse(
            governance.allow_tool_call()
        )

    def test_budget_blocks_tools(self):

        governance = Governance()

        governance.record_cost(
            MAX_BUDGET_USD
        )

        self.assertFalse(
            governance.allow_tool_call()
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)
