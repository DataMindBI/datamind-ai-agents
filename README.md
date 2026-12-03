# DataMind AI Agents — Multi-Agent Orchestration + MCP

This demo routes business questions to 12 specialized agents. A Model Context
Protocol (MCP) server lets them query a synthetic property dataset at runtime.
The agents prepare drafts and recommendations for a human to review and act on.

> **Everything here runs on synthetic data.** The demo universe is a fictional firm,
> **Northwind Property Group**, populated by a fixed-seed generator (`faker`). No real
> people, clients, entities, properties, or figures appear anywhere in this repo.

---

## Architecture

```mermaid
flowchart TD
    U["Task / request"] --> R{"router.md<br/>which agent?"}
    R --> COS["chief-of-staff<br/>(orchestrator)"]

    COS --> ADV["Advisory & audit agents<br/>solutions · security · compliance · federal<br/>finance · real-estate · product"]
    COS --> BLD["Builder agents<br/>backend-architect · data-engineer"]

    BLD -->|"MCP tool calls"| MCP["northwind-property<br/>MCP server (FastMCP)"]
    MCP --> DATA["(Synthetic CSV<br/>star schema)"]

    ADV -.->|"reads first"| CTX["NORTHWIND_CONTEXT.md<br/>shared knowledge base"]
    BLD -.->|"reads first"| CTX
    COS -.->|"reads first"| CTX
```

**Flow:** a task is routed (via `router.md` / `INTEGRATION.md`) to the **chief-of-staff**,
which orchestrates the right specialist(s). Every agent reads the shared
`NORTHWIND_CONTEXT.md` first. Builder agents query a synthetic star-schema dataset
through the **MCP server**. Advisors draft and humans decide.

---

## The 12 agents

Each agent is a real Claude Code subagent (YAML frontmatter + system-prompt body) that
can be invoked standalone or chained. See [`agents/`](agents/).

| Agent | Does | Mode |
|-------|------|------|
| **chief-of-staff** | Orchestrates and prioritizes; routes work and preps decisions | orchestrate |
| **solutions-architect** | Scopes client opportunities into phased, buildable solutions | advise |
| **backend-architect** | Designs services, APIs, and data-access layers | build |
| **data-engineer** | Builds pipelines, warehouse/lakehouse models, data-quality checks | build |
| **security-architect** | Threat-models and hardens the self-hosted stack | advise |
| **compliance-auditor** | Runs CMMC / NIST / SOC 2 gap analysis and POA&Ms | advise |
| **federal-contracts-specialist** | Positions small-business set-asides; bid/no-bid discipline | advise |
| **finance-strategist** | Forecasts cash, sets pricing, weighs capital moves | advise |
| **controller-bookkeeper** | Multi-entity books, reconciliations, financial statements | draft/record |
| **real-estate-investor** | Underwrites deals; buy / hold / sell / refi analysis | advise |
| **operations-manager** | Tracks SOWs/hours; runs property & STR ops; writes SOPs | draft/coordinate |
| **product-manager** | Scopes MVPs, user stories, and build-vs-buy calls | advise |

Supporting docs: [`router.md`](agents/router.md) (which-agent lookup),
[`INTEGRATION.md`](agents/INTEGRATION.md) (decision tree, chaining playbooks, handoff
standard), and [`NORTHWIND_CONTEXT.md`](agents/NORTHWIND_CONTEXT.md) (the shared brief).

---

## Draft-only doctrine

> **Agents draft and propose; humans approve and act.**
> No agent autonomously sends, signs, submits, files, transfers funds, or transmits to
> third parties — ever. Advisory and audit agents are **read-only** by design; only the
> builder agents may write code, and even they never execute irreversible external
> actions. Sensitive output is tagged 🔴 / 🟡 / 🟢 and account numbers / SSNs / DOBs are
> masked. See `NORTHWIND_CONTEXT.md §8`.

The demo shows how to route work, ground a draft in source data, and place human
approval before an external action.

## How I use AI in engineering

I use AI to explore implementation options and surface edge cases. I set the
business rules and acceptance criteria, then review the evidence before release.
In my [Power BI labor and billing sample](https://github.com/DataMindBI/datamind-powerbi-analytics/pull/5),
Desktop testing caught a DAX error that static checks missed. The corrected report
reproduced the expected hours, cost, and billing totals after a clean extraction.

---

## The MCP server

[`mcp_server/`](mcp_server/) contains a working **FastMCP** server, `northwind-property`,
that exposes the synthetic dataset as three typed tools:

- `list_properties()` — the portfolio
- `property_pnl(property_id)` — revenue, expenses, NOI for one property
- `occupancy(month)` — occupancy % across properties for a month

It is credential-free (config via env / `.env.example`) and ships with a Claude Desktop /
Claude Code config snippet and a sample tool-call transcript. See
[`mcp_server/README.md`](mcp_server/README.md).

---

## Quickstart

```bash
# 1. Activate the agents in Claude Code (user scope)
pwsh ./sync-agents.ps1

# 2. Run the MCP server
cd mcp_server
pip install -r requirements.txt
python northwind_mcp.py
```

Then, in Claude Code: *"Use the real-estate-investor to compare NOI across the portfolio"* —
the agent reads the shared context and calls the MCP tools to answer.

---

## Repository layout

```
datamind-ai-agents/
├─ agents/
│  ├─ NORTHWIND_CONTEXT.md         shared knowledge base (read first)
│  ├─ router.md                    which-agent quick lookup
│  ├─ INTEGRATION.md               decision tree, chaining, handoff standard
│  └─ <12 agent definitions>.md
├─ mcp_server/
│  ├─ northwind_mcp.py             FastMCP server (3 tools)
│  ├─ requirements.txt
│  ├─ .env.example
│  ├─ data/                        synthetic CSV star schema
│  └─ README.md
├─ sync-agents.ps1                 copy agent defs → ~/.claude/agents
├─ CONTRIBUTING.md                 setup and contribution checks
├─ LICENSE                         MIT
└─ README.md
```

## Notes & attribution

- All data is **synthetic** (fixed-seed `faker`); Northwind Property Group is fictional.
- Agent-library structure inspired by the open **agency-agents** pattern (MIT); personas,
  responsibilities, and context here are original to this repo.
- Licensed under the [MIT License](LICENSE) — © 2026 DataMind Consulting.

---

<sub>Built by **Ronald K. "Kenny" Bush** — Founder & Principal, DataMind Consulting ·
U.S. Navy veteran · Virginia SWaM-certified (#845287) · [datamindbi.com](https://datamindbi.com)</sub>
