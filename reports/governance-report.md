# Governance and Spend-Control Report

## Project Overview

Domain-Specific Claude Agent for Logistics Customer Support.

Model: claude-sonnet-4-6
Framework: Claude Agent SDK
Language: Python
Environment: Read-only simulation

## Governance Architecture

The system uses a PreToolUse hook to evaluate tool
permissions before execution.

Authorized capabilities include order lookup,
shipment tracking and specialist delegation.

Unauthorized tools are denied.

## Spend-Control Configuration

| Control | Configured Value |
|---|---|
| Agent budget threshold | $0.25 |
| Session budget threshold | $0.25 |
| Maximum agent turns | 10 |
| Maximum session messages | 5 |
| Single-request timeout | 120 seconds |

Budget thresholds are not guaranteed hard billing caps.

## Security Controls

- API credentials stored in environment variables.
- Explicit tool permission restrictions.
- Governance checks before tool execution.
- Audit logging for custom tool calls.
- Refund execution disabled in the live agent.
- Simulated customer and shipment records.
- No real financial transactions.

## Human Approval

Refund requests requiring approval must be escalated.
The current implementation does not connect to a live
human approval or payment processing service.

## Performance Monitoring

The agent records the following metrics:

- Session ID
- Execution status
- Number of turns
- Custom tool calls
- API cost in USD
- Token usage
- Execution latency

## Observed Results

Previous live executions demonstrated specialist
invocation, governance permission checks, order lookup
and shipment tracking tool invocation.

Windows Unicode output errors were encountered.
UTF-8 configuration was added to address the issue.

## Validation Requirements

Final interaction reports must be reviewed for errors.
Session memory and unauthorized-action prevention
must be verified before claiming successful tests.

## Conclusion

The system demonstrates a governed logistics agent
with reusable domain instructions, custom tools,
specialist agents and configured spending controls.

The implementation is a read-only simulation and
is not intended for production financial operations.
