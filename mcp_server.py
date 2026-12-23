# mcp_server.py
# MCP Server: Exposes Agents as Tools for AI

from fastmcp import FastMCP
from agents.supervisor import Supervisor

mcp = FastMCP("hospital-readmission")
supervisor = Supervisor()

@mcp.tool()
def check_readmission(patient_id: str, age: int, diagnosis: str) -> dict:
    """Check 30-day readmission risk using Multi-Agent system"""
    result = supervisor.run(patient_id, {"age": age, "diagnosis": diagnosis})
    return result

@mcp.tool()
def get_patient_history(patient_id: str) -> dict:
    """Get patient history via SQL Agent"""
    from agents.sql_agent import SQLAgent
    return SQLAgent().run(patient_id)

@mcp.tool()
def find_similar_patients(age: int, diagnosis: str) -> dict:
    """Find similar past patients via Retriever Agent"""
    from agents.retriever_agent import RetrieverAgent
    return RetrieverAgent().run({"age": age, "diagnosis": diagnosis})

if __name__ == "__main__":
    mcp.run()