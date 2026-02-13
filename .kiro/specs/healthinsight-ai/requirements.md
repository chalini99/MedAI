# Requirements Document

## Introduction

HealthInsight AI is a full-stack health analytics dashboard that enables users to upload medical reports, visualize health metrics, track trends over time, and receive automated risk classifications. The system provides an intuitive interface for managing health data with real-time analytics and visual feedback.

## Glossary

- **System**: The HealthInsight AI application (frontend and backend combined)
- **Frontend**: The React-based user interface
- **Backend**: The FastAPI server handling data processing and storage
- **Report**: A medical document uploaded by a user containing health metrics
- **Health_Metric**: A measurable health indicator (glucose, cholesterol, hemoglobin, etc.)
- **Risk_Level**: A classification of health status (Low, Moderate, High)
- **Dashboard**: The main overview page displaying summary statistics
- **Report_Store**: The in-memory storage system for uploaded reports
- **Metric_Extractor**: The component that parses health metrics from uploaded reports
- **Risk_Classifier**: The component that assigns risk levels based on health metrics

## Requirements

### Requirement 1: Application Layout and Navigation

**User Story:** As a user, I want a consistent navigation structure, so that I can easily access different sections of the application.

#### Acceptance Criteria

1. THE Frontend SHALL display a fixed sidebar on the left side of the screen
2. THE Sidebar SHALL contain navigation links for Dashboard, Upload Report, My Reports, and Health Trends
3. WHEN a user clicks a navigation link, THE Frontend SHALL navigate to the corresponding page without page reload
4. THE Frontend SHALL apply a light gray background color (#F5F7FA) to the main content area
5. THE Frontend SHALL maintain the sidebar position while scrolling the main content

### Requirement 2: Dashboard Overview

**User Story:** As a user, I want to see a summary of my health data, so that I can quickly understand my current health status.

#### Acceptance Criteria

1. WHEN a user navigates to the Dashboard, THE Frontend SHALL display four metric cards: Total Reports, Tests Analyzed, Critical Alerts, and Latest Report Date
2. THE Dashboard SHALL display a Recent Reports section showing the most recently uploaded reports
3. THE Dashboard SHALL display a Health Alerts panel on the right side
4. WHEN a health alert is critical, THE Frontend SHALL highlight it with red styling
5. THE Frontend SHALL fetch dashboard statistics from the Backend via GET /dashboard-stats endpoint

### Requirement 3: Report Upload

**User Story:** As a user, I want to upload medical reports, so that the system can analyze my health data.

#### Acceptance Criteria

1. WHEN a user navigates to Upload Report page, THE Frontend SHALL display a drag-and-drop file upload interface
2. WHEN a user drops a file or selects a file, THE Frontend SHALL send the file to the Backend via POST /upload endpoint
3. WHEN the Backend receives a file upload, THE Metric_Extractor SHALL extract health metrics from the report
4. WHEN metrics are extracted, THE Risk_Classifier SHALL assign a risk level based on the metric values
5. WHEN a report is processed, THE Backend SHALL store the report in the Report_Store
6. WHEN upload is successful, THE Frontend SHALL redirect the user to the Dashboard
7. IF the upload fails, THEN THE Frontend SHALL display an error message to the user

### Requirement 4: Risk Classification Logic

**User Story:** As a user, I want my reports to be automatically classified by risk level, so that I can identify health concerns quickly.

#### Acceptance Criteria

1. WHEN glucose level is greater than 110 OR cholesterol level is greater than 220, THE Risk_Classifier SHALL assign a High risk level
2. WHEN glucose level is between 100 and 110 OR cholesterol level is between 200 and 220, THE Risk_Classifier SHALL assign a Moderate risk level
3. WHEN all health metrics are within normal ranges, THE Risk_Classifier SHALL assign a Low risk level
4. THE Risk_Classifier SHALL include the risk level in the stored report data

### Requirement 5: Report Listing

**User Story:** As a user, I want to view all my uploaded reports, so that I can review my health history.

#### Acceptance Criteria

1. WHEN a user navigates to My Reports page, THE Frontend SHALL fetch all reports from the Backend via GET /reports endpoint
2. THE Frontend SHALL display each report as a card with report details
3. WHEN displaying a report, THE Frontend SHALL show a risk badge with color coding
4. WHEN risk level is Low, THE Frontend SHALL display a green badge
5. WHEN risk level is Moderate, THE Frontend SHALL display a yellow badge
6. WHEN risk level is High, THE Frontend SHALL display a red badge

### Requirement 6: Health Trends Visualization

**User Story:** As a user, I want to see trends in my health metrics over time, so that I can track my health progress.

#### Acceptance Criteria

1. WHEN a user navigates to Health Trends page, THE Frontend SHALL fetch trend data from the Backend via GET /trends endpoint
2. THE Frontend SHALL display a line chart showing glucose levels over time
3. THE Frontend SHALL display a line chart showing cholesterol levels over time
4. THE Frontend SHALL display a line chart showing hemoglobin levels over time
5. THE Frontend SHALL display a bar chart showing the distribution of risk levels across all reports
6. THE Frontend SHALL use the Recharts library for all data visualizations

### Requirement 7: Backend API Endpoints

**User Story:** As a developer, I want well-defined API endpoints, so that the frontend can communicate with the backend effectively.

#### Acceptance Criteria

1. THE Backend SHALL expose a POST /upload endpoint that accepts file uploads
2. THE Backend SHALL expose a GET /reports endpoint that returns all stored reports
3. THE Backend SHALL expose a GET /dashboard-stats endpoint that returns dashboard statistics
4. THE Backend SHALL expose a GET /trends endpoint that returns trend data for charts
5. THE Backend SHALL enable CORS to allow frontend requests
6. THE Backend SHALL return JSON responses for all endpoints

### Requirement 8: Data Storage

**User Story:** As a developer, I want a simple storage mechanism, so that the application can function without database setup.

#### Acceptance Criteria

1. THE Backend SHALL store all reports in an in-memory data structure
2. WHEN the Backend receives a new report, THE Report_Store SHALL append it to the in-memory list
3. WHEN the Backend is restarted, THE Report_Store SHALL be empty
4. THE Report_Store SHALL maintain reports in the order they were uploaded

### Requirement 9: UI Design and Styling

**User Story:** As a user, I want a clean and professional interface, so that the application feels trustworthy and easy to use.

#### Acceptance Criteria

1. THE Frontend SHALL use white cards with rounded-xl corners for content containers
2. THE Frontend SHALL apply soft shadows to cards for depth perception
3. THE Frontend SHALL use Tailwind CSS for all styling
4. THE Frontend SHALL use Lucide React icons for all iconography
5. WHEN a user hovers over interactive elements, THE Frontend SHALL display hover animations
6. THE Frontend SHALL be fully responsive across desktop, tablet, and mobile screen sizes

### Requirement 10: Metric Extraction

**User Story:** As a developer, I want a metric extraction system, so that health data can be parsed from uploaded reports.

#### Acceptance Criteria

1. WHEN a report is uploaded, THE Metric_Extractor SHALL extract glucose, cholesterol, and hemoglobin values
2. FOR the current implementation, THE Metric_Extractor SHALL use mock extraction logic to generate sample metrics
3. THE Metric_Extractor SHALL return extracted metrics in a structured format
4. THE Metric_Extractor SHALL handle reports that may not contain all expected metrics
