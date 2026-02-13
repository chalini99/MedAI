# Start Backend Server

## Quick Start (Simplified Version)

```bash
cd backend
python main_simple.py
```

This will start the server at: http://127.0.0.1:8000

## Test Upload

```bash
python test_upload.py
```

## API Endpoints

- POST http://127.0.0.1:8000/api/v1/reports/upload
- GET http://127.0.0.1:8000/api/v1/reports
- GET http://127.0.0.1:8000/api/v1/reports/{id}

## Swagger Docs

http://127.0.0.1:8000/docs

## Frontend Configuration

Frontend is configured to connect to:
- Base URL: http://127.0.0.1:8000/api/v1
- Upload endpoint: /reports/upload
- Field name: "file"
