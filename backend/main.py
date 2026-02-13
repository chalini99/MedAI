from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import random

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage
reports = []


# -----------------------------
# Risk Classification Function
# -----------------------------
def classify_risk(glucose, cholesterol):
    if glucose > 110 or cholesterol > 220:
        return "High"
    elif glucose > 100 or cholesterol > 200:
        return "Moderate"
    else:
        return "Low"


# -----------------------------
# Upload Endpoint
# -----------------------------
@app.post("/upload")
async def upload_report(file: UploadFile = File(...)):
    # Mock extracted metrics
    glucose = random.randint(90, 130)
    cholesterol = random.randint(180, 250)
    hemoglobin = round(random.uniform(11, 15), 1)

    risk = classify_risk(glucose, cholesterol)

    report = {
        "id": len(reports) + 1,
        "filename": file.filename,
        "date": datetime.now().strftime("%d/%m/%Y"),
        "glucose": glucose,
        "cholesterol": cholesterol,
        "hemoglobin": hemoglobin,
        "risk": risk
    }

    reports.append(report)

    return report


# -----------------------------
# Get All Reports
# -----------------------------
@app.get("/reports")
def get_reports():
    return reports


# -----------------------------
# Dashboard Stats
# -----------------------------
@app.get("/dashboard-stats")
def get_dashboard_stats():
    total_reports = len(reports)
    total_tests = total_reports * 3
    critical_alerts = len([r for r in reports if r["risk"] == "High"])
    latest_date = reports[-1]["date"] if reports else None

    return {
        "total_reports": total_reports,
        "tests_analyzed": total_tests,
        "critical_alerts": critical_alerts,
        "latest_report": latest_date
    }


# -----------------------------
# Trends Data
# -----------------------------
@app.get("/trends")
def get_trends():
    return {
        "glucose": [
            {"date": r["date"], "value": r["glucose"]}
            for r in reports
        ],
        "cholesterol": [
            {"date": r["date"], "value": r["cholesterol"]}
            for r in reports
        ],
        "hemoglobin": [
            {"date": r["date"], "value": r["hemoglobin"]}
            for r in reports
        ]
    }
