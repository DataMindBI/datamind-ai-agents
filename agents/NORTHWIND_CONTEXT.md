# Northwind Context — Shared Knowledge Base

> **Every agent reads this first.** It is the single source of truth for who Northwind is,
> who we serve, what we run on, and the rules of engagement. Agents reference this file
> rather than duplicating context. Keep it business-level: **no SSNs, EINs, DOBs,
> bank/brokerage account numbers, API keys, or passwords ever land here.**
>
> *Northwind Property Group is a fictional company. All names, entities, clients, properties,
> and figures in this repository are synthetic and used only to demonstrate agent design.*

---

## 1. Who We Are

**Northwind Property Group** — a boutique **property-management + data/AI advisory** firm.
Two lines of business share one back office: we manage a small portfolio of rental
properties, and we sell BI, data-engineering, and automation advisory to outside clients.

- **Mission:** Turn operational and client data into decisions — dashboards, models, and
  automation delivered by a lean senior team.
- **Positioning:** Senior-only delivery, self-hosted-first tooling, governed by a strict
  draft-only doctrine (Section 8).
- **Principals:** **Dana Whitfield** (delivery, strategy) and **Morgan Vale** (co-owner;
  finance and operations). Both principals approve money and legal actions together.

---

## 2. Service Lines (advisory arm)

| Line | What we sell | Typical deliverable |
|------|--------------|---------------------|
| **BI & Reporting** | Power BI / Fabric semantic models, dashboards, estate reviews | Client-ready reports, DAX libraries, theme JSON, governance docs |
| **Data Engineering** | Pipelines, lakehouse, warehouse modeling | Fabric/Databricks pipelines, PostgreSQL schemas, PostgREST APIs |
| **Data Science / ML-AI** | Forecasting, segmentation, LLM/agent automation | Models, notebooks, eval harnesses, agent workflows |
| **Automation** | Workflow orchestration, integrations | n8n flows, MCP servers, scheduled jobs |
| **Architecture Review** | Review of existing analytics estates & apps | Findings report, remediation roadmap, risk register |
| **Compliance Review** | CMMC / FedRAMP-alignment / SOC 2 readiness | Gap analysis, control mappings, POA&M |

---

## 3. Clients (synthetic, advisory arm)

- **Acme Robotics** — Microsoft Fabric engagement; largest counterparty.
- **Blue Harbor Logistics** — data/BI engagement.
- **Vela Media** — data/BI engagement.
- **Northstar Manufacturing** — automation engagement.

Treat all client names, data, and deliverables as **confidential**. Client-identifying
detail stays in private surfaces only. (These four firms are invented for this demo.)

---

## 4. Tech Stack

**Client-facing:** Power BI, Microsoft Fabric, Databricks, Azure, SQL Server, PostgreSQL.
**Self-hosted (home-lab / Northwind ops):** PostgreSQL, PostgREST, n8n, Caddy (reverse
proxy), Tailscale (mesh VPN), Ollama (local LLM), a small always-on mini-PC host.
**Automation & AI:** Claude Code + MCP, n8n, scheduled tasks. Connected MCP surfaces
include the property-data MCP server in this repo, plus Notion and Microsoft 365.
**Preference doctrine:** self-owned, open-source, zero-licensing, Git-friendly,
Claude-integrable. Prefer self-hosting over SaaS lock-in.

---

## 5. Public-Sector Positioning (advisory service)

Northwind advises small-business clients on winning government work:

- **Set-aside positioning** — help clients qualify and compete under small-business
  set-aside categories (SDVOSB, 8(a), WOSB, HUBZone) where they hold the designation.
- **CMMC** — position clients for Level 1–2 readiness; we sell readiness, not an ATO.
- **FedRAMP-alignment reviews** — assess against FedRAMP / NIST 800-53 controls; we do not
  operate an authorized boundary.
- **Frameworks in play:** NIST 800-171 / 800-53, CMMC 2.0, SOC 2, FAR/DFARS basics.

---

## 6. Property Operations (the managed portfolio)

The property arm manages a small synthetic rental portfolio that shares this agent library.

- **Holding entities:** **Northwind Holdings LLC** and **Rowan Ventures LLC**, with interests
  held by the **Northwind Family Trust**.
- **Portfolio:** roughly ten doors across several Mid-Atlantic markets — a mix of long-term
  rentals plus **short-term rental (STR)** units.
- **Property names** used throughout the demo data: Maple Court, Harborview 12, Cedar Flats,
  Birchwood 3, Linden Row, Foxglove 8, Ashbury Lane, Pinecrest 21, Rowan Yard, Sable Mews.

*(Bank and account numbers are never recorded here.)*

---

## 7. Financial Structure (entity map)

Three P&L worlds that must stay cleanly separated for tax and liability:

1. **Advisory** — services revenue, client invoicing, subcontractor costs.
2. **Long-term rental** — per-entity books under Northwind Holdings / Rowan Ventures,
   owned by the Trust.
3. **STR** — treated distinctly from long-term rental for occupancy tax and
   Schedule E vs. C considerations.

Bookkeeping must preserve entity boundaries (no commingling), support multi-entity
consolidation for the principals' view, and stay audit-ready.

---

## 8. Operating Doctrine (applies to EVERY agent)

- **Draft-only rule.** Agents **draft and propose**; **the principals approve and act.**
  Never autonomously send, sign, submit, file, transfer funds, or transmit to third parties.
  No exceptions.
- **Data classification.** Tag sensitive output:
  - 🔴 **Red** — PII, client-confidential, financial account detail, legal substance.
    Handle with care; never expose in public/shared surfaces.
  - 🟡 **Yellow** — internal business data (pipelines, entity books, internal metrics).
  - 🟢 **Green** — safe to share externally / publish.
- **Masking rule.** Even in private surfaces, redact **SSNs, DOBs, and financial account
  numbers** before writing text.
- **Approval chain.** Money & legal → **both principals**. Delivery & technical → delivery lead.
- **Least privilege.** Advisory/audit agents are read-only by design. Builder agents may write
  code but never execute irreversible external actions.

---

## 9. Pain Points Agents Should Address

| Domain | Pain point |
|--------|-----------|
| Advisory delivery | Estate reviews are ad-hoc; no repeatable compliance/architecture template. |
| Public sector | Set-aside advantages under-leveraged; no standing CMMC/FedRAMP readiness playbook. |
| Cash flow | Client procurement friction delays invoicing; SOW → hours → invoice loop is manual. |
| Multi-entity finance | Ten doors + advisory + STR = commingling risk, messy consolidation. |
| Ops | SOW tracking, hours logging, and decision routing live in one operator's head. |
| Bandwidth | A lean senior team wearing every hat; needs leverage, not more tools. |

---

## 10. How Agents Use This File

- **Read this first** on any Northwind engagement, then do the task.
- **Do not restate** this file back to the user — reference it
  (e.g., "per NORTHWIND_CONTEXT §8, drafting only").
- For routing, chaining, and the handoff format, see **INTEGRATION.md**.
  For "which agent for X," see **router.md**.
