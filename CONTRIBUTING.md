# Contributing

Preview agent installation from the repository root with `pwsh ./sync-agents.ps1 -WhatIf`. Run `pwsh ./sync-agents.ps1` to copy the 12 agent definitions to your Claude Code user directory. The shared context, routing, and integration documents stay in the repository.

Follow the [MCP server guide](mcp_server/README.md) to install dependencies and verify the three read-only tools against the bundled fixtures. Keep fixtures synthetic and document the seed and row counts if you replace them.

Preserve the draft-only workflow. Agents propose work and prepare drafts for a human to approve and carry out.
