from fastapi import APIRouter, UploadFile, File, HTTPException
from datetime import datetime
import uuid

router = APIRouter(prefix="/reports", tags=["Reports"])

# In-memory storage
REPORTS_STORE = []

@router.post("/upload")
async def upload_report(file: UploadFile = File(...)):
    """Upload and process medical report - Simplified for testing"""
    try:
        # Read file content
        file_content = await file.read()
        
        if not file_content:
            raise HTTPException(status_code=400, detail="Empty file")
        
        # Create report
        report_id = str(uuid.uuid4())
        
        # Mock data for testing
        mock_parameters = [
            {"parameter": "Glucose", "value": "95", "unit": "mg/dL", "reference_range": "70-100"},
            {"parameter": "Hemoglobin", "value": "14.5", "unit": "g/dL", "reference_range": "12-17"},
            {"parameter": "Cholesterol", "value": "185", "unit": "mg/dL", "reference_range": "<200"}
        ]
        
        report = {
            "id": report_id,
            "filename": file.filename,
            "upload_date": datetime.now(),
            "user_email": "test@example.com",
            "technical_summary": f"Report '{file.filename}' processed successfully.",
            "patient_summary": "Your test results look normal.",
            "parameters": mock_parameters,
            "abnormalities": [],
            "severity_score": 0.0,
            "recommendations": [
                {"title": "Maintain Healthy Lifestyle", "description": "Continue regular check-ups."}
            ],
            "xai": {
                "highlighted_parameters": [],
                "evidence_snippets": ["All values within normal range"],
                "confidence_score": 0.85
            }
        }
        
        REPORTS_STORE.append(report)
        
        return {
            "success": True,
            "report_id": report["id"],
            "message": "Report uploaded successfully",
            "filename": file.filename
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@router.get("/")
async def get_reports():
    """Get all reports"""
    return [
        {
            "id": r["id"],
            "filename": r["filename"],
            "upload_date": r["upload_date"].isoformat(),
            "severity_score": r["severity_score"]
        } for r in REPORTS_STORE
    ]

@router.get("/{report_id}")
async def get_report(report_id: str):
    """Get specific report by ID"""
    report = next((r for r in REPORTS_STORE if r["id"] == report_id), None)
    
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    
    return {
        "id": report["id"],
        "filename": report["filename"],
        "upload_date": report["upload_date"].isoformat(),
        "technical_summary": report["technical_summary"],
        "patient_summary": report["patient_summary"],
        "parameters": report["parameters"],
        "abnormalities": report["abnormalities"],
        "recommendations": report["recommendations"],
        "xai": report["xai"]
    }
