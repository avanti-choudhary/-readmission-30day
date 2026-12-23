# agents/sql_agent.py
# SQL Agent: Gets patient history from Database

class SQLAgent:
    def run(self, patient_id: str):
        print(f"[SQL] Fetching history for {patient_id}...")
        return {
            "patient_id": patient_id,
            "prior_visits": 3,
            "last_visit_days_ago": 12,
            "medications": ["Metformin", "Insulin"]
        }