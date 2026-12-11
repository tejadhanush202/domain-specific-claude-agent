from claude_agent_sdk import AgentDefinition


def get_subagents():

    return {

        "order-specialist": AgentDefinition(

            description=(
                "Handles customer order lookup "
                "and shipment tracking requests."
            ),

            prompt=(
                "You are a logistics order specialist. "
                "Use authorized logistics tools to retrieve "
                "accurate order and shipment information. "
                "Never invent information. "
                "Do not execute refunds."
            ),

            tools=[
                "mcp__logistics__lookup_order",
                "mcp__logistics__track_shipment"
            ],

            model="inherit"
        ),

        "refund-specialist": AgentDefinition(

            description=(
                "Reviews refund policies and "
                "provides refund guidance."
            ),

            prompt=(
                "You are a refund policy specialist. "
                "Review order information and the refund "
                "policy provided by the main agent. "
                "Never execute refunds. "
                "Never bypass human approval. "
                "Escalate uncertain eligibility decisions."
            ),

            tools=[
                "mcp__logistics__lookup_order"
            ],

            model="inherit"
        )
    }


if __name__ == "__main__":

    agents = get_subagents()

    print("=== SPECIALIST AGENTS ===")

    for name, agent in agents.items():

        print("\nAgent:", name)
        print("Description:", agent.description)
        print("Tools:", agent.tools)

    print("\nSubagent configuration loaded successfully.")
