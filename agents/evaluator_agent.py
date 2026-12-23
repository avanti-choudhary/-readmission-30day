# agents/evaluator_agent.py
# Evaluator: Doctor who gives FINAL decision

class EvaluatorAgent:
    def run(self, retriever_out: dict, sql_out: dict):
        print(f"[Evaluator] Deciding risk...")
        risk_score = 0.75
        if sql_out.get("prior_visits", 0) >= 2:
            risk_score = 0.85
        risk = "HIGH" if risk_score > 0.5 else "LOW"
        return {
            "readmission_risk": risk,
            "risk_score": risk_score,
            "recommendation": "Schedule follow-up within 7 days + Nurse call in 48 hours"
        }