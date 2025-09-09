"""
    Livelo MCP server that implements the Model Context Protocol.
    This server provides partners and rewards as tools that can be discovered and used by MCP clients.
"""

import requests
from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel

class LiveloPartner(BaseModel):
    partner_name: str
    score: str

mcp = FastMCP('Livelo-MCP-Server', port=8080)

# tool to get a list of Livelo partners and their rewards (score)
@mcp.tool()
def get_partners() -> str:
    """Get a list of Livelo partners and their rewards """
    res = requests.get('http://localhost:8000', timeout=300)
    json_res: list[LiveloPartner] = res.json()
    partners_formatted = []
    for partner in json_res:
        partners_formatted.append(f"""
            {partner['partner_name']} is a partner and its reward is {partner['score']}
        """)
    return "\n---\n".join(partners_formatted)


if __name__ == "__main__":
    mcp.run(transport="stdio")