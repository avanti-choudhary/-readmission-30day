# mcp_prediction_server.py
# MCP Server 2: PREDICTION - Model + Agents

from fastmcp import FastMCP
from agents.supervisor import Supervisor

mcp = FastMCP("prediction-server")
supervisor = Supervisor()

@mcp.tool()
def predict_readmission(patient_id: str, age: int, diagnosis: str) -> dict:
    """Predict 30-day readmission risk via Multi-Agent"""
    return supervisor.run(patient_id, {"age": age, "diagnosis": diagnosis})

if __name__ == "__main__":
    mcp.run()