from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from typing import List
from datetime import datetime
import uuid

from models.schemas import ReportResponse, ReportListItem, Parameter, Abnormality, Recommendation, XAIExplanation

from core.security import get_current_user
from utils.file_utils import FileUtils
from services.ocr_service import OCRService
from services.deidentify_service import DeidentifyService
from services.preprocessing_service import PreprocessingService
from services.entity_extraction_service import EntityExtractionService
from services.summarization_service import SummarizationService
from services.simplification_service import SimplificationService
from services.xai_service import XAIService
from services.recommendation_service import RecommendationService

router = APIRouter(prefix="/reports", tags=["Reports"])

# In-memory storage (replace with database in production)
REPORTS_STORE = []

@router.post("/upload", response_model=ReportResponse)
async def upload_report(
    file: UploadFile = File(...)
):

    """Upload and process medical report"""
    try:
        # 1. Validate file
        is_valid, message = FileUtils.validate_file(file)
        if not is_valid:
            raise HTTPException(status_code=400, detail=message)
        
        # 2. Read file content
        file_content = await FileUtils.read_file_content(file)
        
        # 3. Extract text (OCR/PDF)
        raw_text = OCRService.extract_text(file_content, file.filename)
        
        if not raw_text:
            raise HTTPException(status_code=400, detail="Could not extract text from file")
        
        # 4. De-identify
        deidentified_text = DeidentifyService.deidentify_text(raw_text)
        
        # 5. Preprocess
        normalized_text = PreprocessingService.normalize_text(deidentified_text)
        parameters = PreprocessingService.extract_parameters(normalized_text)
        
        # 6. Extract entities
        entity_data = EntityExtractionService.extract_entities(parameters, normalized_text)
        
        # 7. Summarize
        summaries = SummarizationService.generate_summaries(
            entity_data["parameters"],
            entity_data["abnormalities"]
        )
        
        # 8. Generate XAI explanation
        xai_explanation = XAIService.generate_explanation(
            entity_data["abnormalities"],
            normalized_text,
            entity_data["parameters"]
        )
        
        # 9. Generate recommendations
        recommendations = RecommendationService.generate_recommendations(
            entity_data["abnormalities"],
            entity_data.get("conditions", [])
        )
        
        # 10. Create report
        report_id = str(uuid.uuid4())
        report = {
            "id": report_id,
            "filename": file.filename,
            "upload_date": datetime.now(),
            "user_email": "demo_user",

            "raw_text": raw_text,
            "deidentified_text": deidentified_text,
            "technical_summary": summaries["technical_summary"],
            "patient_summary": summaries["patient_summary"],
            "parameters": entity_data["parameters"],
            "abnormalities": entity_data["abnormalities"],
            "severity_score": entity_data["severity_score"],
            "recommendations": recommendations,
            "xai": xai_explanation
        }
        
        REPORTS_STORE.append(report)
        
        # Format response
        return ReportResponse(
            id=report["id"],
            filename=report["filename"],
            upload_date=report["upload_date"],
            technical_summary=report["technical_summary"],
            patient_summary=report["patient_summary"],
            parameters=[
                Parameter(
                    name=p["parameter"],
                    value=p["value"],
                    unit=p.get("unit", ""),
                    reference_range=p.get("reference_range", ""),
                    is_abnormal=any(a["parameter"] == p["parameter"] for a in report["abnormalities"])
                ) for p in report["parameters"]
            ],
            abnormalities=[
                Abnormality(**a) for a in report["abnormalities"]
            ],
            recommendations=[
                Recommendation(**r) for r in report["recommendations"]
            ],
            xai=XAIExplanation(**report["xai"])
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing report: {str(e)}")

@router.get("", response_model=List[ReportListItem])

async def get_reports():

    """Get all reports for current user"""
    user_reports = [
        r for r in REPORTS_STORE 
        if r["user_email"] == current_user["sub"]
    ]
    
    return [
        ReportListItem(
            id=r["id"],
            filename=r["filename"],
            upload_date=r["upload_date"],
            severity_score=r["severity_score"]
        ) for r in user_reports
    ]

@router.get("/{report_id}", response_model=ReportResponse)
async def get_report(report_id: str, current_user: dict = Depends(get_current_user)):
    """Get specific report by ID"""
    report = next((r for r in REPORTS_STORE if r["id"] == report_id), None)
    
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    
    
        raise HTTPException(status_code=403, detail="Access denied")
    
    return ReportResponse(
        id=report["id"],
        filename=report["filename"],
        upload_date=report["upload_date"],
        technical_summary=report["technical_summary"],
        patient_summary=report["patient_summary"],
        parameters=[
            Parameter(
                name=p["parameter"],
                value=p["value"],
                unit=p.get("unit", ""),
                reference_range=p.get("reference_range", ""),
                is_abnormal=any(a["parameter"] == p["parameter"] for a in report["abnormalities"])
            ) for p in report["parameters"]
        ],
        abnormalities=[Abnormality(**a) for a in report["abnormalities"]],
        recommendations=[Recommendation(**r) for r in report["recommendations"]],
        xai=XAIExplanation(**report["xai"])
    )
