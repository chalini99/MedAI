from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from datetime import datetime
import uuid

app = FastAPI()

# Enable CORS (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage
REPORTS = []

@app.get("/")
def root():
    return {"message": "HealthInsight Backend Running"}

# Upload and analyze report
@app.post("/upload")
async def upload_report(file: UploadFile = File(...)):

    # Fake analysis (so it works for any file)
    report_id = str(uuid.uuid4())

    report = {
        "id": report_id,
        "filename": file.filename,
        "upload_date": datetime.now(),
        "summary": "The lab results appear mostly normal.",
        "risk_level": "Low",
        "parameters": [
            {"name": "Hemoglobin", "value": "13.5", "unit": "g/dL", "is_abnormal": False},
            {"name": "WBC Count", "value": "6.2", "unit": "x10^3/uL", "is_abnormal": False},
            {"name": "Platelets", "value": "250", "unit": "x10^3/uL", "is_abnormal": False},
        ],
        "recommendations": [
            "Maintain a balanced diet.",
            "Exercise regularly.",
            "Stay hydrated."
        ]
    }

    REPORTS.append(report)

    return report


@app.get("/reports")
def get_reports():
    return REPORTS


@app.get("/reports/{report_id}")
def get_report(report_id: str):
    for r in REPORTS:
        if r["id"] == report_id:
            return r
    return {"error": "Report not found"}
