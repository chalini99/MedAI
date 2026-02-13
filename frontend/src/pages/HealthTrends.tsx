import { useEffect, useState } from 'react'
import { getTrends } from '../services/api'
import TrendLineChart from '../components/TrendLineChart'
import RiskDistributionChart from '../components/RiskDistributionChart'

const HealthTrends = () => {
  const [trends, setTrends] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchTrends = async () => {
      try {
        const data = await getTrends()
        setTrends(data)
      } catch (error) {
        console.error('Error fetching trends:', error)
      } finally {
        setLoading(false)
      }
    }
    fetchTrends()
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
        <h1 className="text-2xl font-bold text-gray-900">Health Trends</h1>
        <p className="text-gray-500 mt-1">Visualize your health metrics over time</p>
      </div>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <TrendLineChart data={trends?.glucose || []} title="Glucose Levels" color="#3b82f6" />
        <TrendLineChart data={trends?.cholesterol || []} title="Cholesterol Levels" color="#10b981" />
        <TrendLineChart data={trends?.hemoglobin || []} title="Hemoglobin Levels" color="#8b5cf6" />
        <RiskDistributionChart data={trends?.risk_distribution || {}} />
      </div>
    </div>
  )
}

export default HealthTrends
