# System Architecture

## Domain-Specific Claude Agent

Logistics customer support using Python and the Claude Agent SDK.

![System Architecture](architecture.png)

## Components

- Main agent: coordinates customer requests.
- Order specialist: order lookup and shipment tracking.
- Refund specialist: policy guidance only.
- MCP server: exposes read-only logistics tools.
- Reusable skill: domain instructions in SKILL.md.
- Session manager: retains context within a running session.
- Governance: tool allowlist, PreToolUse hook and usage controls.
- Local JSON: simulated logistics records.

## Configured limits

- SDK budget threshold: $0.25 (not a guaranteed billing cap).
- Maximum agent turns: 10.
- Maximum custom tool calls: 15.
- Single-request timeout: 120 seconds.
- Session message limit: 5.
- Refund execution disabled; no real financial transactions.

## Verification and limitations

This diagram represents the intended configuration. Live specialist delegation, session memory and permission enforcement require verification. Human approval is not connected to a live service.
