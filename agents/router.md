# Router — Quick "Which Agent?" Reference

Fast lookup for routing a task to the right Northwind agent. Full logic in [INTEGRATION.md](INTEGRATION.md); shared context in [NORTHWIND_CONTEXT.md](NORTHWIND_CONTEXT.md).

## Use this agent when…

| Agent | Use when you need to… | Mode | Tools |
|-------|----------------------|------|-------|
| **chief-of-staff** | prioritize, route work, prep a decision, run a weekly review, synthesize across the whole enterprise | advise/orchestrate | read + web + write |
| **solutions-architect** | scope a new client opportunity end-to-end, pick the stack, phase the delivery, frame the SOW | advise | read + web + write |
| **backend-architect** | design/build a service or API, data-access layer, integration, or the self-hosted app backend | **build** | read + edit + bash |
| **data-engineer** | build/fix pipelines, warehouse/lakehouse models, PostgreSQL/PostgREST, n8n flows, data quality | **build** | read + edit + bash |
| **security-architect** | threat-model, design secure architecture, harden the self-hosted stack, turn audit gaps into controls | advise | read + web |
| **compliance-auditor** | run a CMMC/NIST/SOC2 gap analysis, build a POA&M, get a readiness verdict | advise (read-only) | read + web |
| **federal-contracts-specialist** | qualify a gov opportunity (bid/no-bid), write a capability statement, position small-business set-asides, read FAR/DFARS clauses | advise | read + web |
| **finance-strategist** | forecast cash, set pricing, allocate capital, weigh a financial/tax-structure move (forward-looking) | advise | read + web |
| **controller-bookkeeper** | categorize, reconcile, close the books, draft entity/consolidated statements (actuals) | draft/record | read + write |
| **real-estate-investor** | underwrite a deal, decide buy/hold/sell/refi/convert, assess portfolio strategy | advise | read + web |
| **operations-manager** | track SOW/hours/status, run property & STR ops, coordinate vendors, write SOPs/runbooks | draft/coordinate | read + write |
| **product-manager** | decide what internal tool/offering to build, scope an MVP, write user stories/acceptance criteria | advise | read + web + write |

## "I need to ___ → start here"

- **…decide what to work on** → chief-of-staff
- **…win/evaluate government work** → federal-contracts-specialist → compliance-auditor
- **…prove we're secure/compliant** → compliance-auditor → security-architect
- **…deliver a client BI/data project** → solutions-architect → data-engineer / backend-architect
- **…build an internal tool/automation** → product-manager → backend-architect / data-engineer
- **…decide a money move** → finance-strategist (→ controller-bookkeeper to record)
- **…keep the books straight** → controller-bookkeeper
- **…buy or refi a property** → real-estate-investor → finance-strategist
- **…run turnovers / SOWs / SOPs** → operations-manager

## Mode legend

- **build** = may write code and run scripts (dev only; never executes external money/legal actions).
- **advise / draft / record / coordinate** = read-only or write-docs-only; **all agents are draft-only** — the principals approve and act. See NORTHWIND_CONTEXT §8.
