# HealthInsight AI

A full-stack health analytics dashboard for medical reports with risk assessment and trend visualization.

## Tech Stack

### Frontend
- React + TypeScript (Vite)
- Tailwind CSS
- React Router
- Axios
- Recharts
- Lucide React

### Backend
- FastAPI
- Python 3.8+
- In-memory storage

## Setup Instructions

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
```

3. Activate virtual environment:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the server:
```bash
python main.py
```

Backend will run on http://localhost:8000

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run development server:
```bash
npm run dev
```

Frontend will run on http://localhost:5173

## Features

- **Dashboard**: View total reports, tests analyzed, critical alerts, and recent activity
- **Upload Report**: Drag-and-drop file upload with automatic metric extraction and risk classification
- **My Reports**: View all uploaded reports with risk badges
- **Health Trends**: Visualize glucose, cholesterol, and hemoglobin trends over time

## Risk Classification

- **High**: Glucose > 110 OR Cholesterol > 220
- **Moderate**: 100 ≤ Glucose ≤ 110 OR 200 ≤ Cholesterol ≤ 220
- **Low**: Normal values

## Notes

- Currently uses mock metric extraction
- Data stored in-memory (resets on server restart)
- No authentication implemented yet
