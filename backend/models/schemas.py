from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# Auth Schemas
class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class User(BaseModel):
    email: EmailStr
    role: str  # patient, doctor

# Report Schemas
class Parameter(BaseModel):
    name: str
    value: str
    unit: Optional[str] = None
    reference_range: Optional[str] = None
    is_abnormal: bool = False

class Abnormality(BaseModel):
    parameter: str
    value: str
    severity: str  # Low, Moderate, High
    description: str

class Recommendation(BaseModel):
    title: str
    description: str

class XAIExplanation(BaseModel):
    highlighted_parameters: List[str]
    evidence_snippets: List[str]
    confidence_score: float

class TrendComparison(BaseModel):
    parameter: str
    previous_value: str
    current_value: str
    change: str
    insight: str

class ReportResponse(BaseModel):
    id: str
    filename: str
    upload_date: datetime
    technical_summary: str
    patient_summary: str
    parameters: List[Parameter]
    abnormalities: List[Abnormality]
    recommendations: List[Recommendation]
    xai: XAIExplanation
    trends: Optional[List[TrendComparison]] = None

class ReportListItem(BaseModel):
    id: str
    filename: str
    upload_date: datetime
    severity_score: float

class CompareRequest(BaseModel):
    report_id_1: str
    report_id_2: str
