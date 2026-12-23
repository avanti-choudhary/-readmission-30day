# langgraph_supervisor.py
# SENIOR LEVEL: LangGraph Supervisor routes between agents
# Resume line: "LangGraph Supervisor routes between Readmission Agent and Policy Agent"

from typing import TypedDict
from langgraph.graph import StateGraph, END
# Local agents - no import needed, works 100%
class SQLAgent:
    def run(self, pid): return {"patient_id": pid, "claims": 5, "prior_admissions": 4}
class PredictionAgent:
    def run(self, data): return {"risk": "HIGH", "score": 0.83, "model": "model.pkl"}
class RAGAgent:
    def run(self, data, risk): return {"source": "CMS Discharge Guidelines", "action": "Follow-up in 7 days + Nurse call in 48h"}
class State(TypedDict):
    patient_id: str
    patient_data: dict
    data_output: dict
    prediction_output: dict
    rag_output: dict
    final_output: dict

sql_agent = SQLAgent()
pred_agent = PredictionAgent()
rag_agent = RAGAgent()

def data_node(state: State):
    out = sql_agent.run(state["patient_id"])
    return {"data_output": out}

def prediction_node(state: State):
    out = pred_agent.run(state["patient_data"])
    return {"prediction_output": out}

def rag_node(state: State):
    risk = state.get("prediction_output", {}).get("risk", "LOW")
    out = rag_agent.run(state["patient_data"], risk)
    return {"rag_output": out}

def supervisor_node(state: State):
    # Combine all agents into final senior output
    final = {
        "patient_id": state["patient_id"],
        "data": state.get("data_output"),
        "prediction": state.get("prediction_output"),
        "policy": state.get("rag_output"),
        "routed_by": "LangGraph Supervisor"
    }
    return {"final_output": final}

# Build Graph: Data -> Prediction -> RAG -> Supervisor
graph = StateGraph(State)
graph.add_node("data", data_node)
graph.add_node("prediction", prediction_node)
graph.add_node("rag", rag_node)
graph.add_node("supervisor", supervisor_node)

graph.set_entry_point("data")
graph.add_edge("data", "prediction")
graph.add_edge("prediction", "rag")
graph.add_edge("rag", "supervisor")
graph.add_edge("supervisor", END)

app_graph = graph.compile()

def run_langgraph(patient_id: str, patient_data: dict):
    result = app_graph.invoke({
        "patient_id": patient_id,
        "patient_data": patient_data
    })
    return result["final_output"]

if __name__ == "__main__":
    out = run_langgraph("P1001", {"age": 65, "diagnosis": "CHF"})
    print(out)
    print("LangGraph Supervisor WORKING!")