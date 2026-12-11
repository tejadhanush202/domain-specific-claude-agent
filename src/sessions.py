import asyncio
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")
from claude_agent_sdk import (
    ClaudeSDKClient,
    AssistantMessage,
    TextBlock,
    ToolUseBlock,
    ResultMessage
)

from src.agent import create_options, governance

SESSION_BUDGET = 0.25
MAX_MESSAGES = 5


async def start_session():

    print("=" * 50)
    print("LOGISTICS CUSTOMER SUPPORT")
    print("Stateful Conversation Session")
    print("Mode: Read-only simulation")
    print("Type 'exit' to close the session")
    print("=" * 50)

    options = create_options()

    # Temporarily disable refund execution.
    options.allowed_tools = [
        "mcp__logistics__lookup_order",
        "mcp__logistics__track_shipment"
    ]

    total_cost = 0.0
    message_count = 0
    session_id = None

    async with ClaudeSDKClient(
        options=options
    ) as client:

        while message_count < MAX_MESSAGES:

            question = input("\nCustomer: ").strip()

            if question.lower() in ["exit", "quit"]:
                break

            if not question:
                continue

            if total_cost >= SESSION_BUDGET:
                print("Session budget reached.")
                break

            start = time.perf_counter()
            message_count += 1

            await client.query(question)

            async for message in client.receive_response():

                if isinstance(message, AssistantMessage):

                    for block in message.content:

                        if isinstance(block, TextBlock):
                            print("\nAgent:", block.text)

                        elif isinstance(block, ToolUseBlock):
                            print("\nTool:", block.name)

                elif isinstance(message, ResultMessage):

                    session_id = message.session_id

                    # SDK result reports cumulative session cost.
                    total_cost = (
                        message.total_cost_usd
                        if message.total_cost_usd is not None
                        else total_cost
                    )

                    governance.total_cost = total_cost

                    print("\n--- Session Metrics ---")
                    print("Session ID:", session_id)
                    print("Messages:", message_count)
                    print("Cost USD:", total_cost)
                    print("Tool calls:", governance.tool_calls)
                    print("Error:", message.is_error)

                    print(
                        "Latency:",
                        round(time.perf_counter() - start, 2),
                        "seconds"
                    )

                    if message.is_error:
                        print("Session stopped due to SDK error.")
                        return

            if total_cost >= SESSION_BUDGET:
                print("Session budget reached.")
                break

    print("\n=== SESSION SUMMARY ===")
    print("Session ID:", session_id)
    print("Customer messages:", message_count)
    print("Total cost USD:", total_cost)
    print("Session closed successfully.")


if __name__ == "__main__":

    try:
        asyncio.run(start_session())

    except KeyboardInterrupt:
        print("\nSession terminated by customer.")
