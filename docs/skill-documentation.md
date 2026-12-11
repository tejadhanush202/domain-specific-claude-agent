# Reusable Skill Documentation

## Skill Name

Logistics Customer Support

## Skill Location

skills/refund_support/SKILL.md

## Purpose

Provide reusable domain instructions for customer
support, order lookup, shipment tracking, refund
policy guidance and escalation.

## Skill Responsibilities

- Identify customer intent.
- Retrieve accurate order information.
- Provide shipment tracking updates.
- Explain refund policies.
- Escalate requests requiring human approval.
- Prevent unauthorized actions.
- Avoid inventing customer information.

## Skill Integration

The main Python agent reads SKILL.md and includes
its contents in the Claude system prompt.

## Specialist Agents

### Order Specialist

Handles order lookup and shipment tracking using
authorized logistics tools.

### Refund Specialist

Provides refund policy guidance and escalation.
Refund execution is disabled.

## Session Management

The session manager supports multi-turn customer
conversations and tracks usage and session costs.

## Governance

- Configured agent budget threshold: $0.25.
- Configured maximum turns: 10.
- Read-only logistics tools.
- Unauthorized tool restrictions.
- No real financial transactions.

## Reusability

The skill can be updated independently of the main
agent implementation to accommodate changes in
customer support procedures.

## Limitations

Live specialist delegation and session context
retention require verification through integration tests.
