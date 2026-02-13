import { useEffect, useState } from 'react'
import { getDashboardStats } from '../services/api'
import MetricCard from '../components/MetricCard'
import HealthAlert from '../components/HealthAlert'
import { FileText, Activity, AlertTriangle, Calendar } from 'lucide-react'

interface DashboardStats {
  total_reports: number
  total_tests: number
  critical_alerts: number
  latest_date: string | null
  recent_reports: any[]
  alerts: any[]
}

const Dashboard = () => {
  const [stats, setStats] = useState<DashboardStats | null>(null)
  const [loading, setLoading] = useState(true)

  const fetchStats = async () => {
    try {
      const data = await getDashboardStats()
      setStats(data)
    } catch (error) {
      console.error('Error fetching dashboard stats:', error)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchStats()
    
    // Refresh every 5 seconds to show new uploads
    const interval = setInterval(fetchStats, 5000)
    return () => clearInterval(interval)
  }, [])

  if (loading) {
    return (
      <div className="p-8 max-w-7xl mx-auto">
        <div className="flex items-center justify-center h-64">
          <div className="text-gray-500">Loading...</div>
        </div>
      </div>
    )
  }

  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-500 mt-1">Overview of your health analytics</p>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <MetricCard
          title="Total Reports"
          value={stats?.total_reports || 0}
          icon={FileText}
          color="blue"
        />
        <MetricCard
          title="Tests Analyzed"
          value={stats?.total_tests || 0}
          icon={Activity}
          color="green"
        />
        <MetricCard
          title="Critical Alerts"
          value={stats?.critical_alerts || 0}
          icon={AlertTriangle}
          color="red"
        />
        <MetricCard
          title="Latest Report"
          value={stats?.latest_date ? new Date(stats.latest_date).toLocaleDateString() : 'N/A'}
          icon={Calendar}
          color="purple"
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <div className="bg-white rounded-xl shadow-sm p-6">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">Recent Reports</h2>
            {stats?.recent_reports && stats.recent_reports.length > 0 ? (
              <div className="space-y-3">
                {stats.recent_reports.map((report) => (
                  <div key={report.id} className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-all">
                    <div className="flex justify-between items-start">
                      <div className="flex-1">
                        <p className="font-medium text-gray-900">{report.filename}</p>
                        <p className="text-sm text-gray-500 mt-1">
                          {new Date(report.upload_date).toLocaleString()}
                        </p>
                      </div>
                      <span className={`px-3 py-1 rounded-full text-xs font-semibold whitespace-nowrap ml-4 ${
                        report.risk_level === 'High' ? 'bg-red-100 text-red-700' :
                        report.risk_level === 'Moderate' ? 'bg-yellow-100 text-yellow-700' :
                        'bg-green-100 text-green-700'
                      }`}>
                        {report.risk_level}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <div className="text-center py-12">
                <p className="text-gray-500">No reports yet</p>
              </div>
            )}
          </div>
        </div>

        <div>
          <div className="bg-white rounded-xl shadow-sm p-6">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">Health Alerts</h2>
            {stats?.alerts && stats.alerts.length > 0 ? (
              <div className="space-y-3">
                {stats.alerts.map((alert, index) => (
                  <HealthAlert key={index} alert={alert} />
                ))}
              </div>
            ) : (
              <div className="text-center py-12">
                <p className="text-gray-500">No alerts</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard
