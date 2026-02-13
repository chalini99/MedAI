# Implementation Plan: HealthInsight AI

## Overview

This implementation plan breaks down the HealthInsight AI health analytics dashboard into discrete coding tasks. The approach follows a bottom-up strategy: starting with project setup, then building core backend functionality, followed by frontend components, and finally integration. Each task builds incrementally to ensure working code at every step.

## Tasks

- [ ] 1. Project setup and structure
  - Create root directory with `frontend/` and `backend/` subdirectories
  - Initialize backend with FastAPI project structure
  - Initialize frontend with Vite + React + TypeScript
  - Install backend dependencies: `fastapi`, `uvicorn`, `python-multipart`
  - Install frontend dependencies: `react-router-dom`, `axios`, `recharts`, `lucide-react`, `tailwindcss`
  - Configure Tailwind CSS in frontend
  - Set up CORS middleware in FastAPI backend
  - Create `.gitignore` files for both frontend and backend
  - _Requirements: 7.5, 9.3_

- [ ] 2. Backend data models and storage
  - [ ] 2.1 Create Pydantic models for health data
    - Define `HealthMetrics` model with optional fields for glucose, cholesterol, hemoglobin, blood pressure
    - Define `Report` model with id, filename, upload_date, metrics, and risk_level fields
    - Create type aliases for risk levels
    - _Requirements: 4.4, 8.1_
  
  - [ ]* 2.2 Write property test for data model validation
    - **Property 20: Metric extraction returns structured data**
    - **Validates: Requirements 10.1, 10.3**

- [ ] 3. Backend risk classification logic
  - [ ] 3.1 Implement risk classifier function
    - Create `classify_risk(metrics: dict) -> str` function
    - Implement high risk logic: glucose > 110 OR cholesterol > 220
    - Implement moderate risk logic: 100 ≤ glucose ≤ 110 OR 200 ≤ cholesterol ≤ 220
    - Implement low risk as default case
    - _Requirements: 4.1, 4.2, 4.3_
  
  - [ ]* 3.2 Write property test for high risk classification
    - **Property 8: High glucose or cholesterol triggers high risk**
    - **Validates: Requirements 4.1**
  
  - [ ]* 3.3 Write property test for moderate risk classification
    - **Property 9: Elevated metrics trigger moderate risk**
    - **Validates: Requirements 4.2**
  
  - [ ]* 3.4 Write property test for low risk classification
    - **Property 10: Normal metrics result in low risk**
    - **Validates: Requirements 4.3**
  
  - [ ]* 3.5 Write property test for risk level inclusion
    - **Property 11: Risk level is included in stored reports**
    - **Validates: Requirements 4.4**

- [ ] 4. Backend metric extraction
  - [ ] 4.1 Implement metric extractor function
    - Create `extract_metrics(content: bytes, filename: str) -> dict` function
    - Implement mock extraction logic generating random glucose (70-140), cholesterol (150-250), hemoglobin (12.0-17.0)
    - Include blood pressure values in mock data
    - Return structured dictionary with all metrics
    - _Requirements: 10.1, 10.2, 10.3_
  
  - [ ]* 4.2 Write property test for missing metrics handling
    - **Property 21: Missing metrics are handled gracefully**
    - **Validates: Requirements 10.4**

- [ ] 5. Backend API endpoints
  - [ ] 5.1 Implement POST /upload endpoint
    - Accept file upload using FastAPI's `UploadFile`
    - Read file content
    - Call `extract_metrics()` to get health metrics
    - Call `classify_risk()` to determine risk level
    - Create Report object with UUID, filename, timestamp, metrics, and risk level
    - Append report to global `reports_store` list
    - Return success response with report ID
    - Add error handling with try-catch and HTTPException
    - _Requirements: 3.2, 3.3, 3.4, 3.5, 7.1_
  
  - [ ]* 5.2 Write property test for upload processing
    - **Property 3: File selection triggers upload**
    - **Property 4: Uploaded files undergo metric extraction**
    - **Property 5: Extracted metrics undergo risk classification**
    - **Property 6: Processed reports are persisted**
    - **Validates: Requirements 3.2, 3.3, 3.4, 3.5**
  
  - [ ] 5.3 Implement GET /reports endpoint
    - Return all reports from `reports_store` as JSON list
    - Convert Report objects to dictionaries
    - _Requirements: 5.1, 7.2_
  
  - [ ]* 5.4 Write property test for report retrieval
    - **Property 16: New reports are retrievable after storage**
    - **Property 17: Report order is preserved**
    - **Validates: Requirements 8.2, 8.4**
  
  - [ ] 5.5 Implement GET /dashboard-stats endpoint
    - Calculate total reports count
    - Calculate total tests analyzed (sum of metrics across all reports)
    - Calculate critical alerts count (reports with "High" risk level)
    - Get latest report date from most recent report
    - Get 5 most recent reports sorted by upload date
    - Generate alerts list for high-risk metrics
    - Return structured response with stats, recent reports, and alerts
    - _Requirements: 2.1, 2.5, 7.3_
  
  - [ ] 5.6 Implement GET /trends endpoint
    - Extract glucose values with dates from all reports
    - Extract cholesterol values with dates from all reports
    - Extract hemoglobin values with dates from all reports
    - Calculate risk distribution counts (Low, Moderate, High)
    - Return structured response with all trend data
    - _Requirements: 6.1, 7.4_
  
  - [ ]* 5.7 Write property test for API JSON responses
    - **Property 15: API responses are JSON formatted**
    - **Validates: Requirements 7.6**

- [ ] 6. Checkpoint - Backend functionality complete
  - Ensure all backend tests pass, ask the user if questions arise.

- [ ] 7. Frontend routing and layout
  - [ ] 7.1 Create App component with React Router
    - Set up BrowserRouter with routes for /, /upload, /reports, /trends
    - Create flex layout with fixed sidebar and scrollable main content
    - Apply background color #F5F7FA to main content area
    - _Requirements: 1.1, 1.3, 1.4_
  
  - [ ] 7.2 Create Sidebar component
    - Implement fixed sidebar with white background and shadow
    - Add navigation links for Dashboard, Upload Report, My Reports, Health Trends
    - Use Lucide React icons for each nav item
    - Use NavLink from react-router-dom for active state styling
    - Apply hover animations to navigation items
    - _Requirements: 1.2, 1.5, 9.5_
  
  - [ ]* 7.3 Write property test for client-side navigation
    - **Property 1: Client-side navigation preserves SPA behavior**
    - **Validates: Requirements 1.3**

- [ ] 8. Frontend API service layer
  - [ ] 8.1 Create API service module
    - Configure Axios instance with base URL pointing to backend
    - Create `uploadReport(file: File)` function
    - Create `getReports()` function
    - Create `getDashboardStats()` function
    - Create `getTrends()` function
    - Add error handling for all API calls
    - _Requirements: 2.5, 3.2, 5.1, 6.1_

- [ ] 9. Frontend Dashboard page
  - [ ] 9.1 Create Dashboard component
    - Fetch dashboard stats on component mount using `getDashboardStats()`
    - Display four metric cards: Total Reports, Tests Analyzed, Critical Alerts, Latest Report Date
    - Create Recent Reports section displaying latest 5 reports as cards
    - Create Health Alerts panel on the right side
    - Apply white cards with rounded-xl corners and shadows
    - _Requirements: 2.1, 2.2, 2.3, 9.1, 9.2_
  
  - [ ] 9.2 Create MetricCard reusable component
    - Accept title, value, and icon as props
    - Style with white background, rounded corners, padding, and shadow
    - Display icon with colored background circle
    - _Requirements: 2.1, 9.1, 9.2_
  
  - [ ] 9.3 Create HealthAlert component
    - Accept alert object with message, severity, and reportId
    - Apply red styling for critical severity alerts
    - Apply yellow styling for warning severity
    - Apply blue styling for info severity
    - _Requirements: 2.4_
  
  - [ ]* 9.4 Write property test for critical alert styling
    - **Property 2: Critical alerts receive visual emphasis**
    - **Validates: Requirements 2.4**

- [ ] 10. Frontend Upload Report page
  - [ ] 10.1 Create UploadReport component
    - Implement drag-and-drop zone with visual feedback
    - Track isDragging, isUploading, and error states
    - Handle file drop and file input selection
    - Call `uploadReport()` API function on file selection
    - Display loading spinner during upload
    - Navigate to dashboard on successful upload
    - Display error message on upload failure
    - _Requirements: 3.1, 3.2, 3.6, 3.7_
  
  - [ ] 10.2 Create DropZone reusable component
    - Accept onFileSelect callback and state props
    - Implement drag enter, drag over, drag leave, and drop handlers
    - Style with dashed border, hover effects, and drag-over state
    - Display upload icon and instructions
    - _Requirements: 3.1, 9.5_
  
  - [ ]* 10.3 Write property test for upload navigation
    - **Property 7: Successful uploads trigger navigation**
    - **Validates: Requirements 3.6**

- [ ] 11. Frontend My Reports page
  - [ ] 11.1 Create MyReports component
    - Fetch all reports on component mount using `getReports()`
    - Display reports in responsive grid (1 column mobile, 2 tablet, 3 desktop)
    - Handle empty state with "No reports yet" message
    - _Requirements: 5.1, 5.2, 9.6_
  
  - [ ] 11.2 Create ReportCard component
    - Accept report object as prop
    - Display filename, upload date, and key metrics
    - Display risk badge with appropriate color (green/yellow/red)
    - Style as white card with rounded corners and shadow
    - Add hover animation (lift effect with shadow increase)
    - _Requirements: 5.2, 5.3, 5.4, 5.5, 5.6, 9.1, 9.2, 9.5_
  
  - [ ]* 11.3 Write property test for report card rendering
    - **Property 12: Reports are displayed as cards**
    - **Property 13: Reports display risk badges**
    - **Validates: Requirements 5.2, 5.3**
  
  - [ ]* 11.4 Write property test for risk badge colors
    - **Property 14: Risk badge colors match risk levels**
    - **Validates: Requirements 5.4, 5.5, 5.6**

- [ ] 12. Frontend Health Trends page
  - [ ] 12.1 Create HealthTrends component
    - Fetch trend data on component mount using `getTrends()`
    - Create layout with 4 chart sections in responsive grid
    - Handle loading state while fetching data
    - Handle empty state when no reports exist
    - _Requirements: 6.1, 9.6_
  
  - [ ] 12.2 Create TrendLineChart component
    - Accept data array and title as props
    - Use Recharts LineChart with responsive container
    - Configure XAxis for dates and YAxis for values
    - Style with colors matching health theme
    - Add tooltip for data point details
    - _Requirements: 6.2, 6.3, 6.4, 6.6_
  
  - [ ] 12.3 Create RiskDistributionChart component
    - Accept risk distribution data as prop
    - Use Recharts BarChart with responsive container
    - Color bars based on risk level (green/yellow/red)
    - Add labels and tooltip
    - _Requirements: 6.5, 6.6_
  
  - [ ]* 12.4 Write unit tests for chart rendering
    - Test that charts render with valid data
    - Test empty state handling
    - Test responsive behavior
    - _Requirements: 6.2, 6.3, 6.4, 6.5_

- [ ] 13. Frontend responsive design and polish
  - [ ] 13.1 Implement responsive breakpoints
    - Test and adjust layouts for mobile (<768px)
    - Test and adjust layouts for tablet (768-1023px)
    - Test and adjust layouts for desktop (≥1024px)
    - Ensure sidebar collapses or adapts on mobile
    - _Requirements: 9.6_
  
  - [ ]* 13.2 Write property test for responsive UI
    - **Property 19: UI adapts to viewport size**
    - **Validates: Requirements 9.6**
  
  - [ ] 13.3 Add hover animations to interactive elements
    - Add hover effects to buttons
    - Add hover effects to cards
    - Add hover effects to navigation links
    - Ensure smooth transitions with CSS
    - _Requirements: 9.5_
  
  - [ ]* 13.4 Write property test for hover interactions
    - **Property 18: Interactive elements respond to hover**
    - **Validates: Requirements 9.5**

- [ ] 14. Integration and end-to-end wiring
  - [ ] 14.1 Configure frontend to connect to backend
    - Set up Vite proxy configuration for development
    - Configure Axios base URL to point to backend API
    - Test all API endpoints from frontend
    - _Requirements: 7.5_
  
  - [ ] 14.2 Test complete upload flow
    - Upload a file from frontend
    - Verify backend processes and stores report
    - Verify frontend redirects to dashboard
    - Verify dashboard displays new report
    - _Requirements: 3.2, 3.3, 3.4, 3.5, 3.6_
  
  - [ ] 14.3 Test complete data flow for all pages
    - Verify Dashboard displays correct stats
    - Verify My Reports shows all uploaded reports
    - Verify Health Trends displays charts with data
    - Test navigation between all pages
    - _Requirements: 2.1, 2.2, 2.3, 5.1, 6.1_
  
  - [ ]* 14.4 Write integration tests for complete flows
    - Test upload → storage → retrieval flow
    - Test dashboard stats calculation
    - Test trends data aggregation
    - _Requirements: 3.5, 8.2_

- [ ] 15. Final checkpoint - Complete application
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- Tasks marked with `*` are optional and can be skipped for faster MVP
- Each task references specific requirements for traceability
- Backend tasks (2-6) should be completed before frontend tasks (7-13) to enable API testing
- Property tests validate universal correctness properties across all inputs
- Unit tests validate specific examples and edge cases
- The implementation uses mock metric extraction - production would require actual report parsing
- In-memory storage means data is lost on server restart
