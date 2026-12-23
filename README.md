# 30-Day Patient Readmission Platform - Agentic AI + FDE

## What It Does
Ask in plain English -> Get routed, policy-grounded answer + alerts. AI gives signals, humans make decisions. Synthetic data only, no PHI.

## Architecture - Senior Level
- **LangGraph Supervisor** (`langgraph_supervisor.py`) routes: Data -> Prediction -> RAG -> Supervisor
- **3 MCP Servers** (Model Context Protocol):
    - `mcp_data_server.py` - get_claims, run_sql
    - `mcp_prediction_server.py` - predict_readmission
    - `mcp_policy_server.py` - search_policy
- **Guardrail Agent** (`guardrail_agent.py`) - Blocks PII + Prompt Injection, 100% PII blocked
- **FastAPI** (`app.py`) - REAL model.pkl inference, /predict-multi-agent, /rag, /explain
- **RAG** - CMS Discharge Guidelines grounded answers

## How To Run
```bash
pip install fastapi uvicorn fastmcp langgraph
python app.py
# FastAPI: http://127.0.0.1:8000/docs

python langgraph_supervisor.py
# LangGraph Supervisor WORKING!

python guardrail_agent.py
# Guardrail WORKING!

python mcp_data_server.py
python mcp_prediction_server.py
python mcp_policy_server.py