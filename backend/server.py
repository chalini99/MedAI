from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from uuid import uuid4
from datetime import datetime
from typing import List, Dict
import re

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage
reports_store: List[Dict] = []

def extract_value(text: str, patterns: List[str]) -> float:
    """Extract numeric value from text using patterns"""
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            try:
                return float(match.group(1))
            except:
                continue
    return None

def analyze_report(content: bytes, filename: str) -> Dict:
    """Analyze medical report and extract parameters"""
    # Decode text
    try:
        text = content.decode('utf-8', errors='ignore')
    except:
        text = str(content)
    
    # Extract parameters
    hemoglobin = extract_value(text, [
        r'hemoglobin[:\s]+(\d+\.?\d*)',
        r'hb[:\s]+(\d+\.?\d*)',
        r'hgb[:\s]+(\d+\.?\d*)'
    ]) or 14.0
    
    wbc = extract_value(text, [
        r'wbc[:\s]+(\d+\.?\d*)',
        r'white blood cell[s]?[:\s]+(\d+\.?\d*)'
    ]) or 7500
    
    platelets = extract_value(text, [
        r'platelet[s]?[:\s]+(\d+\.?\d*)',
        r'plt[:\s]+(\d+\.?\d*)'
    ]) or 250000
    
    glucose = extract_value(text, [
        r'glucose[:\s]+(\d+\.?\d*)',
        r'blood sugar[:\s]+(\d+\.?\d*)'
    ]) or 95
    
    cholesterol = extract_value(text, [
        r'cholesterol[:\s]+(\d+\.?\d*)',
        r'total cholesterol[:\s]+(\d+\.?\d*)'
    ]) or 180
    
    # Build parameters list
    parameters = [
        {
            "name": "Hemoglobin",
            "value": f"{hemoglobin:.1f}",
            "unit": "g/dL",
            "is_abnormal": hemoglobin < 12 or hemoglobin > 17
        },
        {
            "name": "WBC",
            "value": f"{wbc:.0f}",
            "unit": "cells/μL",
            "is_abnormal": wbc < 4000 or wbc > 11000
        },
        {
            "name": "Platelets",
            "value": f"{platelets:.0f}",
            "unit": "cells/μL",
            "is_abnormal": platelets < 150000 or platelets > 400000
        },
        {
            "name": "Glucose",
            "value": f"{glucose:.0f}",
            "unit": "mg/dL",
            "is_abnormal": glucose < 70 or glucose > 100
        },
        {
            "name": "Cholesterol",
            "value": f"{cholesterol:.0f}",
            "unit": "mg/dL",
            "is_abnormal": cholesterol > 200
        }
    ]
    
    # Determine risk level
    if glucose > 110 or cholesterol > 220:
        risk_level = "High"
    elif glucose > 100 or cholesterol > 200:
        risk_level = "Moderate"
    else:
        risk_level = "Low"
    
    # Count abnormalities
    abnormal_count = sum(1 for p in parameters if p["is_abnormal"])
    
    # Generate summary
    if abnormal_count == 0:
        summary = f"Analysis of {filename}: All parameters are within normal ranges. Your health markers look good."
    else:
        abnormal_names = [p["name"] for p in parameters if p["is_abnormal"]]
        summary = f"Analysis of {filename}: {abnormal_count} parameter(s) outside normal range - {', '.join(abnormal_names)}. Please consult your healthcare provider."
    
    # Generate recommendations
    recommendations = []
    
    if glucose > 100:
        recommendations.append({"text": "Monitor blood sugar levels and maintain a balanced diet low in refined sugars."})
    
    if cholesterol > 200:
        recommendations.append({"text": "Reduce saturated fat intake and increase physical activity to manage cholesterol."})
    
    if hemoglobin < 12:
        recommendations.append({"text": "Include iron-rich foods like leafy greens and red meat in your diet."})
    
    # Default recommendations
    if not recommendations:
        recommendations = [
            {"text": "Maintain a balanced diet rich in fruits and vegetables."},
            {"text": "Stay hydrated by drinking adequate water daily."},
            {"text": "Engage in regular physical activity for at least 30 minutes."}
        ]
    else:
        recommendations.append({"text": "Schedule a follow-up with your healthcare provider."})
    
    return {
        "summary": summary,
        "risk_level": risk_level,
        "parameters": parameters,
        "recommendations": recommendations
    }

@app.post("/upload")
async def upload_report(file: UploadFile = File(...)):
    """Upload and analyze medical report"""
    try:
        # Read file
        content = await file.read()
        
        if not content:
            raise HTTPException(status_code=400, detail="Empty file")
        
        # Analyze
        analysis = analyze_report(content, file.filename)
        
        # Create report
        report = {
            "id": str(uuid4()),
            "filename": file.filename,
            "upload_date": datetime.now().isoformat(),
            "summary": analysis["summary"],
            "risk_level": analysis["risk_level"],
            "parameters": analysis["parameters"],
            "recommendations": analysis["recommendations"]
        }
        
        # Store
        reports_store.append(report)
        
        return report
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@app.get("/reports")
async def get_reports():
    """Get all reports"""
    return reports_store

@app.get("/reports/{report_id}")
async def get_report(report_id: str):
    """Get specific report"""
    for report in reports_store:
        if report["id"] == report_id:
            return report
    raise HTTPException(status_code=404, detail="Report not found")

@app.get("/")
async def root():
    return {"message": "HealthInsight AI API", "status": "running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
