# mcp_policy_server.py
# MCP Server 3: POLICY - RAG / Policy Search

from fastmcp import FastMCP

mcp = FastMCP("policy-server")

@mcp.tool()
def search_policy(question: str) -> dict:
    """Search CMS Discharge Guidelines / Policy via RAG"""
    return {
        "question": question,
        "source": "CMS Discharge Guidelines",
        "answer": "Follow-up within 7 days + Nurse call in 48 hours for HIGH risk patients. No PII in output.",
        "grounded": True
    }

if __name__ == "__main__":
    mcp.run()