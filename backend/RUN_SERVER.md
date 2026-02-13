# Run HealthInsight AI Backend

## Quick Start

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements_minimal.txt
```

### 2. Start Server

```bash
python server.py
```

Server runs at: **http://127.0.0.1:8000**

## Test Endpoints

### Upload Report

```bash
curl -X POST http://127.0.0.1:8000/upload \
  -F "file=@sample_lab_report.txt"
```

### Get All Reports

```bash
curl http://127.0.0.1:8000/reports
```

### Get Specific Report

```bash
curl http://127.0.0.1:8000/reports/{report_id}
```

## API Documentation

Swagger UI: http://127.0.0.1:8000/docs

## Features

✅ Single file backend (server.py)
✅ No complex dependencies
✅ No authentication
✅ No OCR/ML libraries
✅ Simple text parsing
✅ In-memory storage
✅ CORS enabled
✅ Works immediately

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | /upload | Upload and analyze report |
| GET | /reports | Get all reports |
| GET | /reports/{id} | Get specific report |

## Response Format

```json
{
  "id": "uuid",
  "filename": "report.txt",
  "upload_date": "2024-01-15T10:30:00",
  "summary": "Analysis of report.txt: All parameters are within normal ranges.",
  "risk_level": "Low",
  "parameters": [
    {
      "name": "Hemoglobin",
      "value": "14.0",
      "unit": "g/dL",
      "is_abnormal": false
    },
    {
      "name": "Glucose",
      "value": "95",
      "unit": "mg/dL",
      "is_abnormal": false
    }
  ],
  "recommendations": [
    {
      "text": "Maintain a balanced diet rich in fruits and vegetables."
    }
  ]
}
```

## Risk Level Logic

- **High**: glucose > 110 OR cholesterol > 220
- **Moderate**: glucose > 100 OR cholesterol > 200
- **Low**: All parameters normal

## Parameters Extracted

- Hemoglobin (g/dL) - Default: 14.0
- WBC (cells/μL) - Default: 7500
- Platelets (cells/μL) - Default: 250000
- Glucose (mg/dL) - Default: 95
- Cholesterol (mg/dL) - Default: 180

## Frontend Integration

Frontend should call:
- Base URL: `http://127.0.0.1:8000`
- Upload: `POST /upload`
- Get reports: `GET /reports`
- Get report: `GET /reports/{id}`

No authentication required.
No special headers needed.
Just send file as multipart/form-data.

## Troubleshooting

### Port already in use

```bash
# Kill process on port 8000
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:8000 | xargs kill -9
```

### CORS errors

Check that frontend is running on:
- http://localhost:5173
- http://127.0.0.1:5173

### Import errors

Make sure you installed dependencies:
```bash
pip install -r requirements_minimal.txt
```

## Success Checklist

- ✅ Server starts without errors
- ✅ Can access http://127.0.0.1:8000
- ✅ Swagger docs load at /docs
- ✅ Upload endpoint accepts files
- ✅ Returns structured JSON
- ✅ Frontend can connect
- ✅ No CORS errors
