# Start HealthInsight AI Backend

## Quick Start

```bash
cd backend
python app.py
```

Server will start at: **http://127.0.0.1:8000**

## Test Endpoints

### Health Check
```bash
curl http://127.0.0.1:8000/health
```

### Upload Report
```bash
curl -X POST http://127.0.0.1:8000/api/v1/upload \
  -F "file=@test_report.txt"
```

### Get All Reports
```bash
curl http://127.0.0.1:8000/api/v1/reports
```

### Dashboard Stats
```bash
curl http://127.0.0.1:8000/api/v1/dashboard-stats
```

## API Documentation

Swagger UI: http://127.0.0.1:8000/docs

## Features

✅ File upload with real analysis
✅ Text extraction from PDF/TXT
✅ Mock medical parameter generation
✅ Risk level classification
✅ In-memory storage
✅ Dashboard statistics
✅ CORS enabled for frontend

## No External Dependencies

- No OpenCV
- No NumPy
- No ML libraries
- Simple text decoding
- Pure Python analysis
