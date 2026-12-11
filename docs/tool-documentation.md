# Custom Tool Documentation

## Domain: Logistics Customer Support

The agent uses custom MCP tools to retrieve simulated
order and shipment information.

## Tool 1: lookup_order

- Purpose: Retrieve customer order information.
- Input: order_id (string).
- Example input: ORD1001.
- Output: Order information from local JSON records.
- Permission: Read-only.
- Governance: Subject to tool-call and budget limits.

## Tool 2: track_shipment

- Purpose: Retrieve shipment tracking information.
- Input: tracking_id (string).
- Output: Shipment status from simulated records.
- Permission: Read-only.
- Governance: Subject to tool-call and budget limits.

## Tool 3: process_refund

- Purpose: Simulated refund processing.
- Input: order_id (string).
- Current status: Disabled in the live agent.
- Human approval: Required for qualifying refunds.
- Real financial transactions: Not supported.

## Security Controls

- Authorized tools are explicitly listed.
- PreToolUse hook checks tool permissions.
- Unauthorized tools are denied.
- Refund execution is not exposed to the live agent.
- API credentials are stored in environment variables.

## Limitations

All customer and shipment records are simulated.
Live permission enforcement requires integration testing.
