# agents/supervisor.py
# Supervisor: Manager who calls 3 Agents

from agents.retriever_agent import RetrieverAgent
from agents.sql_agent import SQLAgent
from agents.evaluator_agent import EvaluatorAgent

class Supervisor:
    def __init__(self):
        self.retriever = RetrieverAgent()
        self.sql = SQLAgent()
        self.evaluator = EvaluatorAgent()

    def run(self, patient_id: str, patient_data: dict):
        print(f"\n[Supervisor] Starting for Patient {patient_id}...")
        sql_out = self.sql.run(patient_id)
        print(f"[Supervisor] SQL Agent done: {sql_out}")
        retriever_out = self.retriever.run(patient_data)
        print(f"[Supervisor] Retriever Agent done: {retriever_out}")
        final = self.evaluator.run(retriever_out, sql_out)
        print(f"[Supervisor] Evaluator Agent done: {final}")
        return {
            "patient_id": patient_id,
            "sql": sql_out,
            "retriever": retriever_out,
            "final_decision": final,
            "system": "Multi-Agent Readmission System"
        }

if __name__ == "__main__":
    sup = Supervisor()
    result = sup.run("P123", {"age": 68, "diagnosis": "Diabetes"})
    print("\n✅ FINAL RESULT:", result)