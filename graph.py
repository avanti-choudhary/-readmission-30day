# graph.py
from agents.supervisor import Supervisor

def run_multi_agent(patient_id: str, patient_data: dict):
    supervisor = Supervisor()
    return supervisor.run(patient_id, patient_data)

if __name__ == "__main__":
    out = run_multi_agent("P123", {"age": 68, "diagnosis": "Diabetes"})
    print("\n🎉 MULTI-AGENT SYSTEM WORKING!")
    print("Risk:", out["final_decision"]["readmission_risk"])
    print("Recommendation:", out["final_decision"]["recommendation"])