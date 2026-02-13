# Design Document: HealthInsight AI

## Overview

HealthInsight AI is a full-stack health analytics dashboard built with React (Vite) on the frontend and FastAPI on the backend. The application follows a client-server architecture with RESTful API communication. The system uses in-memory storage for simplicity and focuses on providing an intuitive interface for health data visualization and risk assessment.

The architecture emphasizes separation of concerns with distinct frontend components for each page, backend endpoints for data operations, and isolated business logic for metric extraction and risk classification.

## Architecture

### High-Level Architecture

```mermaid
graph TB
    subgraph Frontend["Frontend (React + Vite)"]
        Router[React Router]
        Dashboard[Dashboard Page]
        Upload[Upload Page]
        Reports[My Reports Page]
        Trends[Health Trends Page]
        Sidebar[Sidebar Navigation]
        API[Axios HTTP Client]
    end
    
    subgraph Backend["Backend (FastAPI)"]
        CORS[CORS Middleware]
        UploadEndpoint[POST /upload]
        ReportsEndpoint[GET /reports]
        StatsEndpoint[GET /dashboard-stats]
        TrendsEndpoint[GET /trends]
        Extractor[Metric Extractor]
        Classifier[Risk Classifier]
        Store[In-Memory Report Store]
    end
    
    Router --> Dashboard
    Router --> Upload
    Router --> Reports
    Router --> Trends
    
    Dashboard --> API
    Upload --> API
    Reports --> API
    Trends --> API
    
    API -->|HTTP Requests| CORS
    CORS --> UploadEndpoint
    CORS --> ReportsEndpoint
    CORS --> StatsEndpoint
    CORS --> TrendsEndpoint
    
    UploadEndpoint --> Extractor
    Extractor --> Classifier
    Classifier --> Store
    
    ReportsEndpoint --> Store
    StatsEndpoint --> Store
    TrendsEndpoint --> Store
```

### Technology Stack

**Frontend:**
- React 18+ with Vite for fast development and optimized builds
- Tailwind CSS for utility-first styling
- React Router v6 for client-side routing
- Axios for HTTP requests
- Recharts for data visualization
- Lucide React for icons

**Backend:**
- FastAPI for high-performance async API
- Python 3.9+
- CORS middleware for cross-origin requests
- In-memory list for data storage

### Deployment Model

- Frontend: Static files served from Vite build output
- Backend: FastAPI server running on port 8000
- Development: Frontend dev server on port 5173, proxying API requests to backend
- Production: Frontend built and served separately, configured to call backend API URL

## Components and Interfaces

### Frontend Components

#### 1. App Component (App.jsx)

Root component that sets up routing and layout structure.

```typescript
interface AppProps {}

function App(): JSX.Element {
  return (
    <div className="flex h-screen bg-gray-50">
      <Sidebar />
      <main className="flex-1 overflow-auto">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/upload" element={<UploadReport />} />
          <Route path="/reports" element={<MyReports />} />
          <Route path="/trends" element={<HealthTrends />} />
        </Routes>
      </main>
    </div>
  );
}
```

#### 2. Sidebar Component (Sidebar.jsx)

Fixed navigation sidebar with links to all pages.

```typescript
interface NavItem {
  name: string;
  path: string;
  icon: LucideIcon;
}

function Sidebar(): JSX.Element {
  const navItems: NavItem[] = [
    { name: "Dashboard", path: "/", icon: LayoutDashboard },
    { name: "Upload Report", path: "/upload", icon: Upload },
    { name: "My Reports", path: "/reports", icon: FileText },
    { name: "Health Trends", path: "/trends", icon: TrendingUp }
  ];
  
  return (
    <aside className="w-64 bg-white shadow-lg fixed h-full">
      {/* Render navigation items */}
    </aside>
  );
}
```

#### 3. Dashboard Component (Dashboard.jsx)

Displays summary statistics, recent reports, and health alerts.

```typescript
interface DashboardStats {
  totalReports: number;
  testsAnalyzed: number;
  criticalAlerts: number;
  latestReportDate: string | null;
}

interface RecentReport {
  id: string;
  uploadDate: string;
  riskLevel: "Low" | "Moderate" | "High";
  metrics: HealthMetrics;
}

function Dashboard(): JSX.Element {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [recentReports, setRecentReports] = useState<RecentReport[]>([]);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  
  useEffect(() => {
    fetchDashboardStats();
  }, []);
  
  async function fetchDashboardStats(): Promise<void> {
    const response = await axios.get("/api/dashboard-stats");
    setStats(response.data.stats);
    setRecentReports(response.data.recentReports);
    setAlerts(response.data.alerts);
  }
  
  return (
    <div className="p-8">
      <MetricCards stats={stats} />
      <RecentReportsSection reports={recentReports} />
      <HealthAlertsPanel alerts={alerts} />
    </div>
  );
}
```

#### 4. UploadReport Component (UploadReport.jsx)

Handles file upload with drag-and-drop interface.

```typescript
interface UploadState {
  isDragging: boolean;
  isUploading: boolean;
  error: string | null;
}

function UploadReport(): JSX.Element {
  const navigate = useNavigate();
  const [state, setState] = useState<UploadState>({
    isDragging: false,
    isUploading: false,
    error: null
  });
  
  async function handleFileUpload(file: File): Promise<void> {
    setState({ ...state, isUploading: true, error: null });
    
    const formData = new FormData();
    formData.append("file", file);
    
    try {
      await axios.post("/api/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" }
      });
      navigate("/");
    } catch (error) {
      setState({ ...state, isUploading: false, error: error.message });
    }
  }
  
  return (
    <div className="p-8">
      <DropZone onFileSelect={handleFileUpload} state={state} />
    </div>
  );
}
```

#### 5. MyReports Component (MyReports.jsx)

Lists all uploaded reports with risk badges.

```typescript
interface Report {
  id: string;
  filename: string;
  uploadDate: string;
  riskLevel: "Low" | "Moderate" | "High";
  metrics: HealthMetrics;
}

function MyReports(): JSX.Element {
  const [reports, setReports] = useState<Report[]>([]);
  
  useEffect(() => {
    fetchReports();
  }, []);
  
  async function fetchReports(): Promise<void> {
    const response = await axios.get("/api/reports");
    setReports(response.data);
  }
  
  return (
    <div className="p-8">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {reports.map(report => (
          <ReportCard key={report.id} report={report} />
        ))}
      </div>
    </div>
  );
}
```

#### 6. HealthTrends Component (HealthTrends.jsx)

Displays trend charts using Recharts.

```typescript
interface TrendData {
  glucoseTrend: DataPoint[];
  cholesterolTrend: DataPoint[];
  hemoglobinTrend: DataPoint[];
  riskDistribution: RiskCount[];
}

interface DataPoint {
  date: string;
  value: number;
}

interface RiskCount {
  riskLevel: string;
  count: number;
}

function HealthTrends(): JSX.Element {
  const [trendData, setTrendData] = useState<TrendData | null>(null);
  
  useEffect(() => {
    fetchTrends();
  }, []);
  
  async function fetchTrends(): Promise<void> {
    const response = await axios.get("/api/trends");
    setTrendData(response.data);
  }
  
  return (
    <div className="p-8">
      <LineChart data={trendData?.glucoseTrend} title="Glucose Trend" />
      <LineChart data={trendData?.cholesterolTrend} title="Cholesterol Trend" />
      <LineChart data={trendData?.hemoglobinTrend} title="Hemoglobin Trend" />
      <BarChart data={trendData?.riskDistribution} title="Risk Distribution" />
    </div>
  );
}
```

### Backend Components

#### 1. Main Application (main.py)

FastAPI application setup with CORS and route registration.

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="HealthInsight AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global in-memory storage
reports_store: List[Report] = []
```

#### 2. Report Upload Endpoint

```python
from fastapi import UploadFile, File, HTTPException
from datetime import datetime
import uuid

@app.post("/upload")
async def upload_report(file: UploadFile = File(...)) -> dict:
    """
    Upload and process a medical report.
    
    Returns:
        dict: Success message with report ID
    """
    try:
        # Read file content
        content = await file.read()
        
        # Extract metrics (mock implementation)
        metrics = extract_metrics(content, file.filename)
        
        # Classify risk level
        risk_level = classify_risk(metrics)
        
        # Create report object
        report = Report(
            id=str(uuid.uuid4()),
            filename=file.filename,
            upload_date=datetime.now().isoformat(),
            metrics=metrics,
            risk_level=risk_level
        )
        
        # Store report
        reports_store.append(report)
        
        return {"message": "Report uploaded successfully", "report_id": report.id}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

#### 3. Reports Retrieval Endpoint

```python
@app.get("/reports")
async def get_reports() -> List[dict]:
    """
    Retrieve all uploaded reports.
    
    Returns:
        List[dict]: List of all reports with metrics and risk levels
    """
    return [report.dict() for report in reports_store]
```

#### 4. Dashboard Statistics Endpoint

```python
@app.get("/dashboard-stats")
async def get_dashboard_stats() -> dict:
    """
    Calculate and return dashboard statistics.
    
    Returns:
        dict: Dashboard stats including totals, alerts, and recent reports
    """
    total_reports = len(reports_store)
    tests_analyzed = sum(len(r.metrics) for r in reports_store)
    critical_alerts = sum(1 for r in reports_store if r.risk_level == "High")
    latest_date = reports_store[-1].upload_date if reports_store else None
    
    # Get 5 most recent reports
    recent_reports = sorted(
        reports_store, 
        key=lambda r: r.upload_date, 
        reverse=True
    )[:5]
    
    # Generate alerts for high-risk metrics
    alerts = generate_alerts(reports_store)
    
    return {
        "stats": {
            "totalReports": total_reports,
            "testsAnalyzed": tests_analyzed,
            "criticalAlerts": critical_alerts,
            "latestReportDate": latest_date
        },
        "recentReports": [r.dict() for r in recent_reports],
        "alerts": alerts
    }
```

#### 5. Trends Data Endpoint

```python
@app.get("/trends")
async def get_trends() -> dict:
    """
    Calculate trend data for visualization.
    
    Returns:
        dict: Trend data for glucose, cholesterol, hemoglobin, and risk distribution
    """
    glucose_trend = [
        {"date": r.upload_date, "value": r.metrics.get("glucose", 0)}
        for r in reports_store
    ]
    
    cholesterol_trend = [
        {"date": r.upload_date, "value": r.metrics.get("cholesterol", 0)}
        for r in reports_store
    ]
    
    hemoglobin_trend = [
        {"date": r.upload_date, "value": r.metrics.get("hemoglobin", 0)}
        for r in reports_store
    ]
    
    # Calculate risk distribution
    risk_counts = {"Low": 0, "Moderate": 0, "High": 0}
    for report in reports_store:
        risk_counts[report.risk_level] += 1
    
    risk_distribution = [
        {"riskLevel": level, "count": count}
        for level, count in risk_counts.items()
    ]
    
    return {
        "glucoseTrend": glucose_trend,
        "cholesterolTrend": cholesterol_trend,
        "hemoglobinTrend": hemoglobin_trend,
        "riskDistribution": risk_distribution
    }
```

#### 6. Metric Extractor

```python
def extract_metrics(content: bytes, filename: str) -> dict:
    """
    Extract health metrics from uploaded report.
    For MVP, uses mock data generation.
    
    Args:
        content: File content as bytes
        filename: Original filename
    
    Returns:
        dict: Extracted health metrics
    """
    import random
    
    # Mock extraction - in production, would parse actual report content
    metrics = {
        "glucose": random.randint(70, 140),
        "cholesterol": random.randint(150, 250),
        "hemoglobin": round(random.uniform(12.0, 17.0), 1),
        "bloodPressureSystolic": random.randint(100, 150),
        "bloodPressureDiastolic": random.randint(60, 100)
    }
    
    return metrics
```

#### 7. Risk Classifier

```python
def classify_risk(metrics: dict) -> str:
    """
    Classify health risk based on metric values.
    
    Args:
        metrics: Dictionary of health metrics
    
    Returns:
        str: Risk level ("Low", "Moderate", or "High")
    """
    glucose = metrics.get("glucose", 0)
    cholesterol = metrics.get("cholesterol", 0)
    
    # High risk conditions
    if glucose > 110 or cholesterol > 220:
        return "High"
    
    # Moderate risk conditions
    if (100 <= glucose <= 110) or (200 <= cholesterol <= 220):
        return "Moderate"
    
    # Low risk (normal values)
    return "Low"
```

## Data Models

### Frontend Data Models

```typescript
interface HealthMetrics {
  glucose?: number;
  cholesterol?: number;
  hemoglobin?: number;
  bloodPressureSystolic?: number;
  bloodPressureDiastolic?: number;
}

interface Report {
  id: string;
  filename: string;
  uploadDate: string;
  metrics: HealthMetrics;
  riskLevel: "Low" | "Moderate" | "High";
}

interface DashboardStats {
  totalReports: number;
  testsAnalyzed: number;
  criticalAlerts: number;
  latestReportDate: string | null;
}

interface Alert {
  id: string;
  message: string;
  severity: "critical" | "warning" | "info";
  reportId: string;
}

interface DataPoint {
  date: string;
  value: number;
}

interface RiskCount {
  riskLevel: string;
  count: number;
}
```

### Backend Data Models

```python
from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime

class HealthMetrics(BaseModel):
    glucose: Optional[int] = None
    cholesterol: Optional[int] = None
    hemoglobin: Optional[float] = None
    bloodPressureSystolic: Optional[int] = None
    bloodPressureDiastolic: Optional[int] = None

class Report(BaseModel):
    id: str
    filename: str
    upload_date: str
    metrics: Dict[str, float]
    risk_level: str  # "Low", "Moderate", or "High"

class DashboardStatsResponse(BaseModel):
    stats: Dict[str, any]
    recentReports: list[Report]
    alerts: list[Dict[str, str]]

class TrendDataPoint(BaseModel):
    date: str
    value: float

class RiskDistribution(BaseModel):
    riskLevel: str
    count: int
```

