# Domain-Specific Claude Agent

## Logistics Customer Support Agent

An AI-powered logistics customer support agent built
using Python and the Claude Agent SDK.

Developed as part of the AI Agentic Engineering and
Forward Deployed Engineering course.

## Project Overview

This project demonstrates a domain-specific AI agent
that handles logistics customer support requests using
custom MCP tools, reusable skills, specialist agents,
session management and governance controls.

## Key Features

- Customer order lookup
- Shipment tracking
- Refund policy guidance
- Specialist agent delegation
- Reusable domain-specific skill
- Multi-turn conversation sessions
- Custom MCP tools
- Governance and permission controls
- API cost and token monitoring
- Automated testing
- Human approval escalation guidance

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Claude Agent SDK | Agent orchestration |
| Claude Sonnet 4.6 | Language model |
| MCP | Custom tool integration |
| JSON | Simulated logistics data |
| Python dotenv | Environment configuration |
| unittest | Automated testing |
| VS Code | Development environment |

## System Architecture

![System Architecture](architecture/architecture.png)

The main agent coordinates customer requests,
specialist agents, reusable instructions and
authorized logistics tools.

The governance layer evaluates tool permissions
before execution.

## Project Structure

    domain-specific-claude-agent/
    |-- architecture/
    |-- config/
    |-- data/
    |-- docs/
    |-- reports/
    |-- skills/
    |   |-- refund_support/
    |       |-- SKILL.md
    |-- src/
    |   |-- agent.py
    |   |-- governance.py
    |   |-- sessions.py
    |   |-- subagents.py
    |   |-- tools.py
    |-- tests/
    |-- .env.example
    |-- .gitignore
    |-- requirements.txt
    |-- README.md

## Installation

Clone the repository:

    git clone https://github.com/tejadhanush202/domain-specific-claude-agent.git

Navigate to the project:

    cd domain-specific-claude-agent

Create a virtual environment:

    python -m venv .venv

Activate the environment on Windows:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

## Environment Configuration

Copy .env.example to .env:

    Copy-Item .env.example .env

Configure the following variables in .env:

    ANTHROPIC_API_KEY=your_api_key_here
    CLAUDE_MODEL=claude-sonnet-4-6

Never commit actual API credentials to GitHub.

## Running the Agent

Run an order lookup:

    python -X utf8 -m src.agent "What is the status of order ORD1001?"

Run an interactive conversation:

    python -X utf8 -u -m src.sessions

Type exit to close the session.

## Custom Tools

| Tool | Responsibility |
|---|---|
| lookup_order | Retrieve order information |
| track_shipment | Retrieve shipment information |
| process_refund | Simulated refund operation; disabled in live agent |

## Specialist Agents

### Order Specialist

Handles order lookup and shipment tracking.

### Refund Specialist

Provides refund policy guidance and escalation.

## Reusable Skill

Location: skills/refund_support/SKILL.md

The skill provides domain-specific instructions
for logistics customer support, policy compliance,
tool usage and escalation.

## Governance and Spend Controls

| Control | Configured Value |
|---|---|
| Agent budget threshold | $0.25 |
| Session budget threshold | $0.25 |
| Maximum agent turns | 10 |
| Maximum session messages | 5 |
| Single-request timeout | 120 seconds |
| Live refund execution | Disabled |

Budget thresholds are not guaranteed hard billing caps.

## Automated Testing

Run the test suite:

    python -X utf8 -m unittest discover -s tests -v

Test coverage is designed to include:

- Order lookup
- Shipment tracking
- Refund policy enforcement
- Governance controls
- Tool permissions
- Agent configuration

Actual test outcomes are recorded in the reports folder.

## Sample Interactions

The reports folder contains execution logs for
customer support scenarios, including order lookup,
shipment tracking, specialist delegation, refund
guidance, unauthorized requests and session testing.

Review the logs for actual outcomes and errors.

## Documentation

- [System Architecture](architecture/architecture.md)
- [Custom Tool Documentation](docs/tool-documentation.md)
- [Reusable Skill Documentation](docs/skill-documentation.md)
- [Governance Report](reports/governance-report.md)

## Limitations

- All logistics records are simulated.
- No real customer systems are connected.
- Live refund execution is disabled.
- No real payments are processed.
- Human approval integration is not implemented.
- Claude API usage requires available API credits.
- Final integration and session test outcomes
  must be verified from actual execution logs.

## Future Enhancements

- Real logistics API integration
- Human approval workflow
- Persistent session storage
- Advanced monitoring dashboard
- Customer support web interface
- Production authentication and authorization

## Conclusion

This project demonstrates the design and implementation
of a governed domain-specific Claude agent using custom
tools, reusable skills, specialist agents and session
management.

The application is an educational read-only simulation.
