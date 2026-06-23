from fastapi import FastAPI
from pydantic import BaseModel

from orchestrator.graph import build_graph

app = FastAPI(title="Agentic AI Intelligent Loan Approval System")


@app.get("/")
def health():
    return {
        "status": "ok",
        "message": "Loan Approval API is running"
    }


class LoanApplication(BaseModel):
    applicant_id: str
    age: int
    income_monthly: float
    employment_type: str
    credit_score: int
    loan_amount: float
    loan_tenure_months: int
    existing_liabilities_monthly: float
    location: str
    application_timestamp: str


@app.post("/loan/apply")
def apply_loan(payload: LoanApplication):

    graph = build_graph()

    result = graph.invoke({
        "application": payload.model_dump()
    })

    return result["final_response"]

@app.post("/loan/apply")
def apply_loan(payload: LoanApplication):

    print("PAYLOAD RECEIVED:")
    print(payload.model_dump())

    graph = build_graph()

    result = graph.invoke({
        "application": payload.model_dump()
    })

    return result["final_response"]