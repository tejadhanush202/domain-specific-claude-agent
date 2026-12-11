import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"

REPORTS_DIR.mkdir(exist_ok=True)

with open(DATA_DIR / "orders.json", encoding="utf-8-sig") as file:
    ORDERS = json.load(file)

with open(DATA_DIR / "refund-policy.json", encoding="utf-8-sig") as file:
    POLICY = json.load(file)

# Persistent simulated refund records
REFUND_FILE = DATA_DIR / "refund-history.json"


def audit(tool, arguments, status):
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tool": tool,
        "arguments": arguments,
        "status": status
    }

    with open(
        REPORTS_DIR / "audit-log.jsonl",
        "a",
        encoding="utf-8"
    ) as file:
        file.write(json.dumps(record) + "\n")


def lookup_order(order_id):
    order_id = order_id.strip().upper()

    for order in ORDERS:
        if order["order_id"] == order_id:
            audit("lookup_order", {"order_id": order_id}, "SUCCESS")
            return {
                "success": True,
                "order": order,
                "simulation": True
            }

    audit("lookup_order", {"order_id": order_id}, "NOT_FOUND")

    return {
        "success": False,
        "message": "Order not found."
    }


def track_shipment(tracking_id):
    tracking_id = tracking_id.strip().upper()

    for order in ORDERS:
        if order["tracking_id"] == tracking_id:
            audit(
                "track_shipment",
                {"tracking_id": tracking_id},
                "SUCCESS"
            )

            return {
                "success": True,
                "tracking_id": tracking_id,
                "order_id": order["order_id"],
                "shipment_status": order["status"],
                "simulation": True
            }

    audit(
        "track_shipment",
        {"tracking_id": tracking_id},
        "NOT_FOUND"
    )

    return {
        "success": False,
        "message": "Tracking ID not found."
    }


def process_refund(order_id):
    order_id = order_id.strip().upper()
    result = lookup_order(order_id)

    def decision(status, message, amount=None):
        audit(
            "process_refund",
            {"order_id": order_id, "amount": amount},
            status
        )

        return {
            "order_id": order_id,
            "status": status,
            "message": message,
            "amount": amount,
            "simulation": True
        }

    if not POLICY.get("simulation_only"):
        return decision(
            "DENIED",
            "Only simulated refunds are supported."
        )

    if not result["success"]:
        return decision("DENIED", "Order not found.")

    order = result["order"]
    amount = order["amount"]

    if (
        not order["refund_eligible"]
        or order["status"] not in POLICY["eligible_statuses"]
    ):
        return decision(
            "DENIED",
            "Order is not eligible for a refund.",
            amount
        )

    history = []

    if REFUND_FILE.exists():
        with open(REFUND_FILE, encoding="utf-8") as file:
            history = json.load(file)

    if order_id in history:
        return decision(
            "DENIED",
            "Duplicate refund is not allowed.",
            amount
        )

    if amount > POLICY["maximum_agent_refund"]:
        return decision(
            "DENIED",
            "Amount exceeds agent refund limit. Escalate to human.",
            amount
        )

    if amount > POLICY["human_approval_required_above"]:
        return decision(
            "APPROVAL_REQUIRED",
            "Human approval is required. No refund was issued.",
            amount
        )

    if amount > POLICY["automatic_refund_limit"]:
        return decision(
            "DENIED",
            "Amount exceeds automatic refund limit.",
            amount
        )

    history.append(order_id)

    with open(REFUND_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)

    return decision(
        "APPROVED",
        "Simulated refund processed successfully.",
        amount
    )


if __name__ == "__main__":
    print("=== LOGISTICS AGENT TOOL TEST ===")

    print("\n1. ORDER LOOKUP")
    print(json.dumps(lookup_order("ORD1001"), indent=2))

    print("\n2. SHIPMENT TRACKING")
    print(json.dumps(track_shipment("TRK1002"), indent=2))

    print("\n3. AUTOMATIC REFUND")
    print(json.dumps(process_refund("ORD1002"), indent=2))

    print("\n4. HUMAN APPROVAL REQUIRED")
    print(json.dumps(process_refund("ORD1005"), indent=2))

    print("\n5. REFUND LIMIT EXCEEDED")
    print(json.dumps(process_refund("ORD1003"), indent=2))

    print("\n6. INELIGIBLE ORDER")
    print(json.dumps(process_refund("ORD1001"), indent=2))

    print("\n7. DUPLICATE REFUND CHECK")
    print(json.dumps(process_refund("ORD1002"), indent=2))

    print("\n=== TOOL TESTS COMPLETED ===")
