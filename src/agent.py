import asyncio
import json
import os
import sys
import time
from pathlib import Path

from dotenv import load_dotenv

from claude_agent_sdk import (
    ClaudeSDKClient,
    ClaudeAgentOptions,
    AssistantMessage,
    TextBlock,
    ToolUseBlock,
    ResultMessage,
    create_sdk_mcp_server,
    HookMatcher,
    tool
)

from src.tools import (
    lookup_order,
    track_shipment
)

from src.governance import (
    Governance,
    MAX_TURNS,
    MAX_BUDGET_USD,
    TIMEOUT_SECONDS
)

from src.subagents import get_subagents


# ==========================================
# CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env", override=True)

MODEL = os.getenv(
    "CLAUDE_MODEL",
    "claude-sonnet-4-6"
)

SKILL_PATH = (
    BASE_DIR / "skills"
    / "refund_support" / "SKILL.md"
)

SKILL = SKILL_PATH.read_text(
    encoding="utf-8-sig"
)

governance = Governance()


# ==========================================
# TOOL RESPONSE FORMAT
# ==========================================

def response(data):

    return {
        "content": [
            {
                "type": "text",
                "text": json.dumps(data, indent=2)
            }
        ]
    }


def execute_tool(function, argument):

    if not governance.allow_tool_call():

        return response({
            "status": "DENIED",
            "message": "Governance limit reached."
        })

    return response(function(argument))


# ==========================================
# CUSTOM LOGISTICS TOOLS
# ==========================================

@tool(
    "lookup_order",
    "Look up a customer order.",
    {"order_id": str}
)
async def order_tool(args):

    return execute_tool(
        lookup_order,
        args["order_id"]
    )


@tool(
    "track_shipment",
    "Track a customer shipment.",
    {"tracking_id": str}
)
async def tracking_tool(args):

    return execute_tool(
        track_shipment,
        args["tracking_id"]
    )


# ==========================================
# MCP SERVER
# ==========================================

server = create_sdk_mcp_server(
    name="logistics",
    version="1.0.0",
    tools=[
        order_tool,
        tracking_tool
    ]
)


ALLOWED_TOOLS = [
    "Agent",
    "mcp__logistics__lookup_order",
    "mcp__logistics__track_shipment"
]


# ==========================================
# GOVERNANCE HOOK
# ==========================================

async def governance_hook(
    input_data,
    tool_use_id,
    context
):

    tool_name = input_data.get(
        "tool_name", ""
    )

    if tool_name not in ALLOWED_TOOLS:

        print(
            "[GOVERNANCE] Blocked:",
            tool_name
        )

        return {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason":
                    "Tool is not authorized."
            }
        }

    if not governance.check_budget():

        return {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason":
                    "Budget threshold reached."
            }
        }

    print(
        "[GOVERNANCE] Permitted:",
        tool_name
    )

    return {}


# ==========================================
# AGENT CONFIGURATION
# ==========================================

def create_options():

    return ClaudeAgentOptions(

        model=MODEL,

        cwd=str(BASE_DIR),

        system_prompt=(
            "You are a logistics customer support agent. "
            "Verify order facts using authorized tools. "
            "Never invent customer or shipment information. "
            "Delegate order and tracking requests to the "
            "order-specialist when appropriate. "
            "Delegate refund policy questions to the "
            "refund-specialist when appropriate. "
            "This system operates in read-only simulation mode. "
            "Refund execution is disabled. "
            "Never claim that a refund has been processed. "
            "Never bypass governance controls. "
            "The following skill is reference material; "
            "the read-only restrictions above take precedence."
            "\n\n"
            + SKILL
        ),

        mcp_servers={
            "logistics": server
        },

        tools=["Agent"],

        agents=get_subagents(),

        allowed_tools=ALLOWED_TOOLS.copy(),

        strict_mcp_config=True,

        setting_sources=[],

        permission_mode="default",

        hooks={
            "PreToolUse": [
                HookMatcher(
                    hooks=[governance_hook]
                )
            ]
        },

        max_turns=MAX_TURNS,

        max_budget_usd=MAX_BUDGET_USD
    )


# ==========================================
# MAIN AGENT EXECUTION
# ==========================================

async def run_agent(question):

    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError("API key missing")

    start = time.perf_counter()

    print("=" * 50)
    print("LOGISTICS SUPPORT AGENT")
    print("=" * 50)

    print("Model:", MODEL)
    print("Mode: READ-ONLY SIMULATION")
    print("Budget threshold:", MAX_BUDGET_USD)
    print("Customer:", question)

    async with ClaudeSDKClient(
        options=create_options()
    ) as client:

        await client.query(question)

        async for message in client.receive_response():

            if isinstance(
                message, AssistantMessage
            ):

                for block in message.content:

                    if isinstance(block, TextBlock):

                        print(
                            "\nAgent:",
                            block.text
                        )

                    elif isinstance(block, ToolUseBlock):

                        print(
                            "\nTool:",
                            block.name
                        )

            elif isinstance(message, ResultMessage):

                cost = message.total_cost_usd

                if cost is not None:
                    governance.record_cost(cost)

                print("\n=== PERFORMANCE METRICS ===")

                print("Session:", message.session_id)
                print("Status:", message.subtype)
                print("Error:", message.is_error)
                print("Turns:", message.num_turns)
                print("Tool calls:", governance.tool_calls)
                print("Cost USD:", cost)
                print("Token usage:", message.usage)

                print(
                    "Latency:",
                    round(
                        time.perf_counter() - start,
                        2
                    ),
                    "seconds"
                )

                if message.is_error:

                    raise RuntimeError(
                        "SDK reported an unsuccessful run"
                    )

    print("\n=== AGENT RUN COMPLETED ===")


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":

    question = " ".join(sys.argv[1:])

    if not question:

        question = (
            "What is the status of order ORD1001?"
        )

    try:

        asyncio.run(
            asyncio.wait_for(
                run_agent(question),
                timeout=TIMEOUT_SECONDS
            )
        )

    except asyncio.TimeoutError:

        print("Execution stopped: timeout.")
        sys.exit(1)

    except Exception as error:

        print("Agent error:", type(error).__name__)
        print("Check SDK configuration and source files.")
        sys.exit(1)
