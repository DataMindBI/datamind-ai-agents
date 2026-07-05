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

The assistant discovers the portfolio, runs a P&L on each door to find the leader,
then checks that door's occupancy. Real output from the shipped data:

```jsonc
// tool call 1 — discover the portfolio
list_properties()
// → [{ "property_id": 1, "property_name": "Maple Court", "units": 24,
//      "city": "West Jacqueline", "state": "NC" }, ... 10 rows ]

// tool call 2 — P&L per door; Linden Row (id 5) leads on NOI
property_pnl(property_id=5)
// → {
//     "property_id": 5,
//     "property_name": "Linden Row",
//     "revenue": 1115649.93,
//     "expenses": 485547.06,
//     "noi": 630102.87,
//     "noi_margin_pct": 56.5
//   }

// tool call 3 — how full was the portfolio (and Linden Row) that month
occupancy(month="2024-03")
// → {
//     "month": "2024-03",
//     "portfolio_occupancy_pct": 91.3,
//     "total_occupied_units": 190,
//     "total_units": 208,
//     "by_property": [
//       { "property_id": 5, "property_name": "Linden Row",
//         "occupied_units": 28, "total_units": 31, "occupancy_pct": 90.3 },
//       ...
//     ]
//   }
```

> **Assistant:** Linden Row leads on profitability — $1,115,650 collected against
> $485,547 of expenses for **$630,103 NOI (56.5% margin)** over the two-year window.
> In March 2024 it ran **90.3% occupancy** (28 of 31 units), right in line with the
> healthy **91.3%** portfolio average.

*All figures above are synthetic, produced by a fixed-seed generator, and match the
CSVs shipped in `data/` exactly.*
