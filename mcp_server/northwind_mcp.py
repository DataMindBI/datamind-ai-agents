"""Northwind Property MCP server.

A small, self-contained Model Context Protocol (MCP) server that exposes the
synthetic Northwind Property Group dataset (CSV star schema) as callable tools.
It is intentionally read-only and credential-free: an AI agent (e.g. Claude Code
or Claude Desktop) connects over stdio and calls the tools below.

All data is synthetic (generated with a fixed seed). No real people, properties,
or figures appear here.

Configuration
-------------
The data directory is resolved in this order:
  1. NORTHWIND_DATA_DIR environment variable
  2. a NORTHWIND_DATA_DIR entry in a local .env file (see .env.example)
  3. the ./data folder next to this script (default)

Run
---
    pip install -r requirements.txt
    python northwind_mcp.py
"""
import os
import pathlib

import pandas as pd
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("northwind-property")


# --------------------------------------------------------------------------- #
# Configuration & data loading
# --------------------------------------------------------------------------- #
def _load_dotenv(env_path: pathlib.Path) -> None:
    """Minimal .env reader (KEY=VALUE lines) so no extra dependency is needed."""
    if not env_path.exists():
        return
    for raw in env_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def _data_dir() -> pathlib.Path:
    _load_dotenv(pathlib.Path(__file__).parent / ".env")
    env = os.environ.get("NORTHWIND_DATA_DIR")
    if env:
        return pathlib.Path(env)
    return pathlib.Path(__file__).parent / "data"


_CACHE: dict[str, pd.DataFrame] = {}


def _table(name: str) -> pd.DataFrame:
    """Load a CSV table by base name, caching the result."""
    if name not in _CACHE:
        fp = _data_dir() / f"{name}.csv"
        if not fp.exists():
            raise FileNotFoundError(
                f"Synthetic table not found: {fp}. "
                f"Generate it with the Northwind seed script first."
            )
        _CACHE[name] = pd.read_csv(fp)
    return _CACHE[name]


# --------------------------------------------------------------------------- #
# Tools
# --------------------------------------------------------------------------- #
@mcp.tool()
def list_properties() -> list[dict]:
    """List every property in the portfolio.

    Returns one record per property with its id, name, unit count, and location.
    Use this first to discover valid `property_id` values for `property_pnl`.
    """
    df = _table("dim_property")
    return df[["property_id", "property_name", "units", "city", "state"]].to_dict(
        orient="records"
    )


@mcp.tool()
def property_pnl(property_id: int) -> dict:
    """Return a simple profit-and-loss summary for one property.

    Aggregates all months in the dataset:
      - revenue  = total rent collected
      - expenses = total operating expenses
      - noi      = net operating income (revenue - expenses)

    Args:
        property_id: the numeric id from `list_properties`.
    """
    props = _table("dim_property")
    match = props[props["property_id"] == property_id]
    if match.empty:
        raise ValueError(
            f"Unknown property_id {property_id}. Call list_properties() for valid ids."
        )
    name = match.iloc[0]["property_name"]

    rent = _table("fact_rent")
    exp = _table("fact_expenses")
    revenue = float(rent.loc[rent["property_id"] == property_id, "rent_collected"].sum())
    expenses = float(exp.loc[exp["property_id"] == property_id, "amount"].sum())
    noi = revenue - expenses

    return {
        "property_id": property_id,
        "property_name": name,
        "revenue": round(revenue, 2),
        "expenses": round(expenses, 2),
        "noi": round(noi, 2),
        "noi_margin_pct": round(100 * noi / revenue, 1) if revenue else 0.0,
    }


@mcp.tool()
def occupancy(month: str) -> dict:
    """Report occupancy for a given month across all properties.

    Args:
        month: a month in "YYYY-MM" form (e.g. "2024-03"). A full "YYYY-MM-DD"
               date is also accepted.

    Returns per-property occupied/total units plus a portfolio-wide occupancy %.
    """
    prefix = month[:7]  # normalise "2024-03-01" -> "2024-03"
    rent = _table("fact_rent")
    props = _table("dim_property")

    rows = rent[rent["date_id"].astype(str).str.startswith(prefix)]
    if rows.empty:
        raise ValueError(
            f"No rent records for month {prefix}. "
            f"Data covers 2024-01 through 2025-12."
        )

    merged = rows.merge(
        props[["property_id", "property_name", "units"]], on="property_id", how="left"
    )
    per_property = [
        {
            "property_id": int(r.property_id),
            "property_name": r.property_name,
            "occupied_units": int(r.occupied_units),
            "total_units": int(r.units),
            "occupancy_pct": round(100 * r.occupied_units / r.units, 1) if r.units else 0.0,
        }
        for r in merged.itertuples(index=False)
    ]
    total_occupied = int(merged["occupied_units"].sum())
    total_units = int(merged["units"].sum())
    return {
        "month": prefix,
        "portfolio_occupancy_pct": round(100 * total_occupied / total_units, 1)
        if total_units
        else 0.0,
        "total_occupied_units": total_occupied,
        "total_units": total_units,
        "by_property": per_property,
    }


if __name__ == "__main__":
    mcp.run()
