import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Landing from "./pages/Landing"
import Sidebar from './components/Sidebar'
import Dashboard from './pages/Dashboard'
import UploadReport from './pages/UploadReport'
import MyReports from './pages/MyReports'
import HealthTrends from './pages/HealthTrends'
import ReportDetails from './pages/ReportDetails'

// Layout wrapper component that shows sidebar
function LayoutWithSidebar({ children }: { children: React.ReactNode }) {
  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex-1 bg-[#F5F7FA]">
        <div className="max-w-7xl mx-auto p-8 space-y-8">
          {children}
        </div>
      </div>
    </div>
  )
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Landing />} />
        <Route path="/dashboard" element={<LayoutWithSidebar><Dashboard /></LayoutWithSidebar>} />
        <Route path="/upload" element={<LayoutWithSidebar><UploadReport /></LayoutWithSidebar>} />
        <Route path="/reports" element={<LayoutWithSidebar><MyReports /></LayoutWithSidebar>} />
        <Route path="/reports/:id" element={<LayoutWithSidebar><ReportDetails /></LayoutWithSidebar>} />
        <Route path="/trends" element={<LayoutWithSidebar><HealthTrends /></LayoutWithSidebar>} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
