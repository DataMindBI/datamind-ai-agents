# Northwind Property MCP Server

A small, self-contained **Model Context Protocol (MCP)** server that exposes the
synthetic Northwind Property Group dataset as callable tools for an AI agent.

## What is MCP?

The [Model Context Protocol](https://modelcontextprotocol.io) is an open standard
that lets AI assistants (Claude Code, Claude Desktop, and others) connect to
external tools and data through a uniform interface. A **client** (the assistant)
launches an MCP **server** as a subprocess and talks to it over stdio using JSON-RPC.
The server advertises a set of typed **tools**; the assistant may call them and feed
the results back into its reasoning.

This server is built with **FastMCP** (`from mcp.server.fastmcp import FastMCP`) and
is deliberately read-only and credential-free — it just reads local CSV files.

## Tools

| Tool | Signature | Returns |
|------|-----------|---------|
| `list_properties` | `list_properties()` | Every property with id, name, unit count, city, state |
| `property_pnl` | `property_pnl(property_id: int)` | Revenue, expenses, NOI, and NOI margin for one property |
| `occupancy` | `occupancy(month: str)` | Per-property and portfolio-wide occupancy % for a month |

## Run it

```bash
pip install -r requirements.txt

# Generate the synthetic data if the ./data folder is empty
# (produced by the repo's Northwind seed script).

python northwind_mcp.py
```

### Configuration

The data directory resolves in this order:

1. `NORTHWIND_DATA_DIR` environment variable
2. a `NORTHWIND_DATA_DIR` entry in a local `.env` file (copy `.env.example` → `.env`)
3. the `./data` folder next to `northwind_mcp.py` (default)

No credentials, tokens, or connection strings are required or accepted.

## Connect it to Claude

### Claude Desktop

Add this to `claude_desktop_config.json` (Settings → Developer → Edit Config):

```json
{
  "mcpServers": {
    "northwind-property": {
      "command": "python",
      "args": ["/absolute/path/to/mcp_server/northwind_mcp.py"],
      "env": {
        "NORTHWIND_DATA_DIR": "/absolute/path/to/mcp_server/data"
      }
    }
  }
}
```

### Claude Code (CLI)

```bash
claude mcp add northwind-property -- python /absolute/path/to/mcp_server/northwind_mcp.py
```

Restart the client; the three tools appear and can be called by name.

## Sample tool-call transcript

> **User:** Which property has the best net operating income, and how full was it in March 2024?

The assistant discovers the portfolio, then calls the tools:

```jsonc
// tool call 1
list_properties()
// → [{ "property_id": 1, "property_name": "Maple Court", "units": 9,
//      "city": "West Jacqueline", "state": "KY" }, ... 10 rows ]

// tool call 2
property_pnl(property_id=1)
// → {
//     "property_id": 1,
//     "property_name": "Maple Court",
//     "revenue": 180455.5,
//     "expenses": 45780.95,
//     "noi": 134674.55,
//     "noi_margin_pct": 74.6
//   }

// tool call 3
occupancy(month="2024-03")
// → {
//     "month": "2024-03",
//     "portfolio_occupancy_pct": 33.9,
//     "total_occupied_units": 20,
//     "total_units": 59,
//     "by_property": [
//       { "property_id": 1, "property_name": "Maple Court",
//         "occupied_units": 4, "total_units": 9, "occupancy_pct": 44.4 },
//       ...
//     ]
//   }
```

> **Assistant:** Maple Court leads on profitability — $180,455 collected against
> $45,781 of expenses for **$134,675 NOI (74.6% margin)**. In March 2024 it ran
> **44.4% occupancy** (4 of 9 units), a touch above the 33.9% portfolio average.

*All figures above are synthetic, produced by a fixed-seed generator.*
