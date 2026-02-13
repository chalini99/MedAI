from fastapi import APIRouter, Depends, HTTPException
from models.schemas import CompareRequest, TrendComparison
from core.security import get_current_user
from services.trend_service import TrendService
from typing import List

router = APIRouter(prefix="/trends", tags=["Trends"])

# Import reports store
from .reports import REPORTS_STORE

@router.post("/compare", response_model=List[TrendComparison])
async def compare_reports(
    request: CompareRequest,
    current_user: dict = Depends(get_current_user)
):
    """Compare two reports and show trends"""
    # Find reports
    report1 = next((r for r in REPORTS_STORE if r["id"] == request.report_id_1), None)
    report2 = next((r for r in REPORTS_STORE if r["id"] == request.report_id_2), None)
    
    if not report1 or not report2:
        raise HTTPException(status_code=404, detail="One or both reports not found")
    
    # Check access
    if report1["user_email"] != current_user["sub"] or report2["user_email"] != current_user["sub"]:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Compare reports
    comparison_data = TrendService.compare_reports(report2, report1)
    
    return [
        TrendComparison(**comp) for comp in comparison_data["comparison"]
    ]
