# AI Medical Report Interpretation Assistant - Backend API

Production-ready FastAPI backend with modular architecture for medical report processing.

## Architecture

```
backend/
├── main_new.py              # FastAPI application entry point
├── core/
│   ├── config.py           # Configuration and settings
│   └── security.py         # JWT authentication & password hashing
├── routers/
│   ├── auth.py            # Authentication endpoints
│   ├── reports.py         # Report upload and retrieval
│   └── trends.py          # Trend analysis and comparison
├── services/
│   ├── ocr_service.py              # PDF/Image text extraction
│   ├── deidentify_service.py       # PII removal
│   ├── preprocessing_service.py    # Text normalization
│   ├── entity_extraction_service.py # Medical entity detection
│   ├── summarization_service.py    # Summary generation
│   ├── simplification_service.py   # Medical term simplification
│   ├── xai_service.py             # Explainable AI
│   ├── recommendation_service.py   # Health recommendations
│   └── trend_service.py           # Trend analysis
├── models/
│   └── schemas.py         # Pydantic models
└── utils/
    └── file_utils.py      # File handling utilities
```

## Features

### 1. Authentication & Security
- JWT-based authentication
- Role-based access (patient, doctor)
- Password hashing with bcrypt
- CORS enabled

### 2. Report Processing Pipeline
1. File upload (PDF/Image)
2. OCR/Text extraction
3. De-identification (remove PII)
4. Text preprocessing
5. Medical entity extraction
6. Abnormality detection
7. Summarization (technical + patient-friendly)
8. Medical term simplification
9. XAI explanations
10. Health recommendations

### 3. Trend Analysis
- Compare multiple reports
- Track parameter changes
- Generate insights

## API Endpoints

### Authentication
```
POST /api/v1/auth/login
Body: {"email": "user@example.com", "password": "password"}
Response: {"access_token": "...", "token_type": "bearer"}
```

### Reports
```
POST /api/v1/reports/upload
Headers: Authorization: Bearer <token>
Body: multipart/form-data with file
Response: Full report analysis

GET /api/v1/reports/
Headers: Authorization: Bearer <token>
Response: List of user's reports

GET /api/v1/reports/{report_id}
Headers: Authorization: Bearer <token>
Response: Detailed report
```

### Trends
```
POST /api/v1/trends/compare
Headers: Authorization: Bearer <token>
Body: {"report_id_1": "...", "report_id_2": "..."}
Response: Comparison and insights
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Install Tesseract OCR (for image processing):
- Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
- Mac: `brew install tesseract`
- Linux: `sudo apt-get install tesseract-ocr`

3. Run the server:
```bash
python main_new.py
```

Or with uvicorn:
```bash
uvicorn main_new:app --reload
```

## Default Test Users

```
Patient:
Email: patient@example.com
Password: patient123

Doctor:
Email: doctor@example.com
Password: doctor123
```

## Response Format

```json
{
  "id": "uuid",
  "filename": "report.pdf",
  "upload_date": "2024-01-01T00:00:00",
  "technical_summary": "Report contains 5 parameters...",
  "patient_summary": "Good news! All your test results...",
  "parameters": [
    {
      "name": "Glucose",
      "value": "95",
      "unit": "mg/dL",
      "reference_range": "70-100",
      "is_abnormal": false
    }
  ],
  "abnormalities": [
    {
      "parameter": "Cholesterol",
      "value": "230 mg/dL",
      "severity": "High",
      "description": "Cholesterol is elevated"
    }
  ],
  "recommendations": [
    {
      "title": "Heart Health",
      "description": "Reduce saturated fats..."
    }
  ],
  "xai": {
    "highlighted_parameters": ["Cholesterol"],
    "evidence_snippets": ["...Cholesterol: 230 mg/dL..."],
    "confidence_score": 0.85
  }
}
```

## Security Notes

- Change SECRET_KEY in production
- Use environment variables for sensitive data
- Implement rate limiting
- Add database instead of in-memory storage
- Add input validation and sanitization
- Implement proper logging

## Production Checklist

- [ ] Replace in-memory storage with database (PostgreSQL/MongoDB)
- [ ] Add proper user registration
- [ ] Implement file storage (S3/local filesystem)
- [ ] Add rate limiting
- [ ] Set up logging and monitoring
- [ ] Configure environment variables
- [ ] Add API documentation
- [ ] Implement caching
- [ ] Add unit tests
- [ ] Set up CI/CD
