"""
data-explorer — a 'talk to your data' MCP server over a local SQLite file.
Read-only (SELECT statements only). Demo data only.

Run in the MCP Inspector:   mcp dev data_explorer.py
Run directly (stdio):       python data_explorer.py
"""
import os
import sqlite3
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("data-explorer")
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sales.db")

def _connect():
    return sqlite3.connect(DB)

@mcp.tool()
def list_tables() -> list:
    """List the tables available in the database."""
    con = _connect()
    try:
        return [r[0] for r in con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    finally:
        con.close()

@mcp.tool()
def describe_table(table: str) -> list:
    """Return the column names and types for a table."""
    con = _connect()
    try:
        return [{"column": r[1], "type": r[2]} for r in con.execute(f"PRAGMA table_info({table})")]
    finally:
        con.close()

@mcp.tool()
def run_query(sql: str) -> list:
    """Run a READ-ONLY SQL query (SELECT only) and return the rows as a list of dicts."""
    if not sql.strip().lower().startswith("select"):
        return [{"error": "only SELECT queries are allowed"}]
    con = _connect()
    try:
        cur = con.execute(sql)
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]
    except sqlite3.Error as e:
        return [{"error": str(e)}]
    finally:
        con.close()

if __name__ == "__main__":
    mcp.run()
