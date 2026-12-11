import math
from datetime import datetime, timezone

MAX_REFUND_USD = 50.0
AUTO_APPROVAL_USD = 25.0
MAX_BUDGET_USD = 0.25
MAX_TURNS = 10
MAX_TOOL_CALLS = 15
TIMEOUT_SECONDS = 120


def audit_log(action, status):
    timestamp = datetime.now(timezone.utc).isoformat()

    print(
        f"[AUDIT] {timestamp} | "
        f"{action} | {status}"
    )


def check_refund_permission(amount):
    if (
        isinstance(amount, bool)
        or not isinstance(amount, (int, float))
        or not math.isfinite(amount)
        or amount <= 0
    ):
        status = "DENIED_INVALID_AMOUNT"

    elif amount > MAX_REFUND_USD:
        status = "DENIED_LIMIT_EXCEEDED"

    elif amount > AUTO_APPROVAL_USD:
        status = "HUMAN_APPROVAL_REQUIRED"

    else:
        status = "AUTO_APPROVED_SIMULATION"

    audit_log("refund_permission", status)

    return status


class Governance:
    def __init__(self):
        self.tool_calls = 0
        self.total_cost = 0.0

    def check_budget(self):
        return self.total_cost < MAX_BUDGET_USD

    def record_cost(self, amount):
        if not math.isfinite(amount) or amount < 0:
            raise ValueError("Invalid cost")

        self.total_cost += amount

        if not self.check_budget():
            audit_log("budget", "LIMIT_REACHED")
            return False

        return True

    def allow_tool_call(self):
        if not self.check_budget():
            audit_log("tool_call", "BUDGET_EXCEEDED")
            return False

        if self.tool_calls >= MAX_TOOL_CALLS:
            audit_log("tool_call", "LIMIT_REACHED")
            return False

        self.tool_calls += 1
        audit_log("tool_call", "ALLOWED")

        return True


if __name__ == "__main__":

    print("=== GOVERNANCE TEST ===")

    for amount in [20, 35, 75, -10]:
        result = check_refund_permission(amount)
        print(f"Refund ${amount}: {result}")

    print("\n=== SPEND CONTROL TEST ===")

    governance = Governance()

    for cost in [0.05, 0.10, 0.12]:
        allowed = governance.record_cost(cost)

        print(
            f"Total cost: "
            f"${governance.total_cost:.2f}"
        )

        print(f"Continue execution: {allowed}")

    print("\n=== TOOL LIMIT TEST ===")

    governance = Governance()
    governance.tool_calls = MAX_TOOL_CALLS

    print(
        "Additional tool call allowed:",
        governance.allow_tool_call()
    )

    print("\nGovernance demonstration completed.")