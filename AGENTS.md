# datamind-ai-agents — Agent Context

**Purpose:** PUBLIC showcase: 12 Claude Code subagents + router, and a FastMCP server ("northwind-property") over a fully synthetic star schema for fictional Northwind Property Group. Demonstrates governed, draft-only multi-agent patterns.
**Stack:** Markdown agent defs, Python (FastMCP, pandas), PowerShell sync script, synthetic CSVs, gitleaks CI. MIT.
**Privacy:** PUBLIC — README guarantees 100% synthetic data. NEVER add real client/business data.

## Commands
- `pwsh ./sync-agents.ps1` (copies agents to `~/.claude/agents`; `-WhatIf` first — side effect outside repo)
- `pip install -r mcp_server/requirements.txt` · `python mcp_server/northwind_mcp.py`

## Do not touch
- `mcp_server/data/` — fixed-seed synthetic star schema; regenerate, don't hand-edit
- `agents/NORTHWIND_CONTEXT.md`, `router.md`, `INTEGRATION.md` — intentionally unsynced shared docs
- Draft-only doctrine is the marketed premise — preserve it

Vault MOC: `Knowledge\vault-command-center\40-projects\datamind-ai-agents.md` (Phase 5)
