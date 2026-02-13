import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'

interface RiskDistributionChartProps {
  data: {
    Low: number
    Moderate: number
    High: number
  }
}

const RiskDistributionChart = ({ data }: RiskDistributionChartProps) => {
  const chartData = [
    { name: 'Low', value: data.Low, fill: '#10b981' },
    { name: 'Moderate', value: data.Moderate, fill: '#f59e0b' },
    { name: 'High', value: data.High, fill: '#ef4444' }
  ]

  return (
    <div className="bg-white rounded-xl shadow-sm p-6 h-80">
      <h2 className="text-lg font-semibold text-gray-900 mb-4">Risk Distribution</h2>
      <ResponsiveContainer width="100%" height="85%">
        <BarChart data={chartData} margin={{ top: 5, right: 10, left: -20, bottom: 5 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
          <XAxis dataKey="name" tick={{ fontSize: 12 }} stroke="#9ca3af" />
          <YAxis tick={{ fontSize: 12 }} stroke="#9ca3af" />
          <Tooltip 
            contentStyle={{ 
              backgroundColor: 'white', 
              border: '1px solid #e5e7eb',
              borderRadius: '8px',
              fontSize: '12px'
            }} 
          />
          <Bar dataKey="value" radius={[8, 8, 0, 0]} />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}

export default RiskDistributionChart
