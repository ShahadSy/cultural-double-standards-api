from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date
from pydantic import validator

app = FastAPI(title="Cultural Double Standards API")

# In-memory storage
double_standards = []

# Pydantic model for input validation
class DoubleStandard(BaseModel):
    behavior: str = Field(..., example="ambitious at work", max_length=100)
    male_label: str = Field(..., example="leader", max_length=50)
    female_label: str = Field(..., example="aggressive", max_length=50)
    context: str = Field(..., example="workplace", max_length=50)
    report_date: date = Field(..., example="2025-08-20")

    @validator("report_date")
    def date_not_future(cls, v):
        if v > date.today():
            raise ValueError("report_date cannot be in the future")
        return v
# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to the Cultural Double Standards API!"}

# POST endpoint – submit a new double standard
@app.post("/double-standards")
def add_double_standard(ds: DoubleStandard):
    ds_id = len(double_standards) + 1
    entry = ds.dict()
    entry["id"] = ds_id
    double_standards.append(entry)
    return {"message": "Example submitted successfully", "id": ds_id}

# GET endpoint – retrieve double standards
@app.get("/double-standards", response_model=List[DoubleStandard])
def get_double_standards(context: Optional[str] = None, behavior: Optional[str] = None):
    results = double_standards
    if context:
        results = [r for r in results if r["context"].lower() == context.lower()]
    if behavior:
        results = [r for r in results if behavior.lower() in r["behavior"].lower()]
    return results

@app.get("/analytics")
def analytics():
    if not double_standards:
        return {"message": "No data yet."}
    
    # Count behaviors
    behavior_count = {}
    for item in double_standards:
        behavior_count[item["behavior"]] = behavior_count.get(item["behavior"], 0) + 1

    # Count contexts
    context_count = {}
    for item in double_standards:
        context_count[item["context"]] = context_count.get(item["context"], 0) + 1

    return {
        "total_examples": len(double_standards),
        "most_common_behavior": max(behavior_count, key=behavior_count.get),
        "most_common_context": max(context_count, key=context_count.get)
    }

