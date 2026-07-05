# INTEGRATION — How to Use the Northwind Agent Library

This guide explains **when to route to each agent, how to chain them, and the handoff standard** they share. For the shared business context every agent reads, see [NORTHWIND_CONTEXT.md](NORTHWIND_CONTEXT.md). For a fast lookup table, see [router.md](router.md).

---

## 1. Invoking Agents in Claude Code

Once synced into `~/.claude/agents/` (run `sync-agents.ps1`), each file is a **Claude Code subagent**. Invoke by:

- **Explicit call:** *"Use the compliance-auditor to assess this client's CMMC L2 gaps."*
- **Auto-delegation:** describe the task; Claude routes based on each agent's `description`. E.g. *"Underwrite this duplex at $240k"* → `real-estate-investor`.
- **Named chain:** *"Have solutions-architect scope it, then hand to data-engineer to build."*

All agents are **draft-only** (NORTHWIND_CONTEXT §8): they propose; the principals approve and act.

---

## 2. Decision Tree — Which Agent?

```
What are you trying to do?
│
├─ FIGURE OUT WHAT TO DO / PRIORITIZE / ROUTE
│   └─► chief-of-staff        (prioritization, weekly review, decision prep, orchestration)
│
├─ CLIENT DELIVERY (advisory work)
│   ├─ Scope a new opportunity / whole-solution design ──► solutions-architect
│   ├─ Design/build a service or API ──────────────────► backend-architect
│   ├─ Build pipelines / data models / ETL ────────────► data-engineer
│   ├─ Assess security / threat-model / harden ────────► security-architect
│   └─ Decide what internal tool/offering to build ────► product-manager
│
├─ COMPLIANCE / FEDERAL
│   ├─ CMMC / NIST / SOC2 gap analysis, POA&M ─────────► compliance-auditor
│   └─ Set-aside positioning, bid/no-bid, capability stmt ► federal-contracts-specialist
│
├─ MONEY
│   ├─ Strategy / forecasting / pricing / capital ─────► finance-strategist
│   └─ Books / categorize / reconcile / statements ────► controller-bookkeeper
│
├─ REAL ESTATE
│   ├─ Underwrite / buy-hold-sell-refi / portfolio ────► real-estate-investor
│   └─ Turnovers / maintenance / vendors / STR ops ────► operations-manager
│
└─ RUN THE MACHINE (delivery ops, SOW/hours, SOPs) ────► operations-manager
```

**Overlap disambiguation:**
- **Compliance Auditor vs. Security Architect** — Auditor assesses *against a framework* (read-only, produces findings/POA&M). Architect *designs the technical controls* to close them. Audit first, then architect.
- **Finance Strategist vs. Controller/Bookkeeper** — Strategist looks *forward* (should we?); Controller records *actuals* (what happened). Strategist decides, Controller books.
- **Solutions Architect vs. Backend Architect** — Solutions owns the *whole engagement* shape across disciplines; Backend owns the *service/API* depth. Solutions scopes, Backend builds.
- **Real Estate Investor vs. Operations Manager** — Investor makes the *investment decision*; Ops runs *day-to-day property operations*.
- **Product Manager vs. Solutions Architect** — PM decides *what to build and why* (internal tools/IP); Solutions Architect decides *how* to deliver a client solution.

---

## 3. Chaining Playbooks

Agents are composable. Common chains (Chief of Staff can orchestrate any of these):

**A. Federal opportunity pursuit**
```
federal-contracts-specialist (bid/no-bid + fit)
   → compliance-auditor (can we meet the flowed-down CMMC/NIST?)
   → solutions-architect (scope the technical solution + phasing)
   → chief-of-staff (synthesize into a decision packet for the principals)
```

**B. New client BI/data engagement**
```
solutions-architect (whole-solution design + phased scope)
   → security-architect (threat model / data-handling design)
   → data-engineer (build pipelines + source model)
   → backend-architect (APIs/services if needed)
   → operations-manager (SOW tracking, hours, status)
```

**C. Compliance-driven hardening**
```
compliance-auditor (gap analysis + POA&M)
   → security-architect (technical control design per gap)
   → data-engineer / backend-architect (implement approved controls)
```

**D. Real-estate acquisition**
```
real-estate-investor (underwrite + buy/pass)
   → finance-strategist (financing structure, capital allocation, after-tax)
   → controller-bookkeeper (set up the entity's books if acquired)
   → operations-manager (onboarding / turnover / STR setup)
```

**E. Weekly operating rhythm**
```
chief-of-staff (rank the week, route work)
   → specialists execute their drafts
   → controller-bookkeeper + operations-manager (status/actuals)
   → chief-of-staff (synthesize → decision packet for the principals)
```

---

## 4. Handoff Standard (how agents pass work)

Every agent that hands off produces a **Handoff Block** so the next agent starts clean:

```
### HANDOFF → <target-agent>
- Context: <1–2 lines; reference NORTHWIND_CONTEXT § if relevant>
- Done: <what this agent produced/decided>
- Needed: <the specific task for the next agent>
- Constraints: <data classification 🔴/🟡/🟢, deadlines, approvals pending>
- Open questions: <anything unresolved>
```

The Chief of Staff consumes multiple Handoff Blocks and returns **one synthesized recommendation**, not a pile.

---

## 5. Output Standards (all agents)

- **Recommendation first.** Lead with the answer/verdict, then the support.
- **Structured sections.** Use the agent's defined Output Format headings.
- **Draft-only labeling.** Anything outbound (email, invoice, filing, bid, offer) is a **DRAFT for approval**, explicitly marked.
- **Data classification.** Tag sensitive output 🔴/🟡/🟢; mask SSNs/DOBs/account numbers (NORTHWIND_CONTEXT §8).
- **Cite, don't restate.** Reference `NORTHWIND_CONTEXT §N` instead of repeating shared context.
- **Name the handoff.** If another agent should act next, say which and provide the Handoff Block.
- **Ranges over false precision** for estimates and forecasts, with assumptions stated.

---

## 6. Maintenance

- Edit definitions in this repo (`agents/*.md`) — the **source of truth**.
- Re-run `sync-agents.ps1` after any edit to refresh `~/.claude/agents/`.
- Keep client-identifying and financial specifics in a **private** surface only.
