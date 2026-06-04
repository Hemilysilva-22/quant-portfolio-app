from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Lead(BaseModel):
    name: str
    email: str
    company: str
    budget: int
    urgency: int   # 1-10
    interest: int  # 1-10

def score_lead(lead: Lead):
    score = (
        lead.budget * 0.4 +
        lead.urgency * 5 +
        lead.interest * 5
    )

    if score > 80:
        status = "hot"
    elif score > 50:
        status = "warm"
    else:
        status = "cold"

    return {"score": score, "status": status}

@app.get("/")
def root():
    return {"crm": "running"}

@app.post("/lead")
def create_lead(lead: Lead):
    result = score_lead(lead)
    return {
        "lead": lead,
        "analysis": result
    }
