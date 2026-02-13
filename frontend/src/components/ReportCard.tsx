interface Report {
  id: string
  filename: string
  upload_date: string
  parameters: Array<{
    name: string
    value: string
    unit: string
    is_abnormal: boolean
  }>
  risk_level: string
  summary: string
}

interface ReportCardProps {
  report: Report
}

const ReportCard = ({ report }: ReportCardProps) => {
  const riskColors = {
    Low: 'bg-green-100 text-green-700',
    Moderate: 'bg-yellow-100 text-yellow-700',
    High: 'bg-red-100 text-red-700'
  }

  return (
    <div className="bg-white rounded-xl shadow-sm p-6 hover:shadow-md hover:-translate-y-1 transition-all">
      <div className="flex justify-between items-start mb-4">
        <h3 className="font-semibold text-gray-900 truncate flex-1 mr-2">{report.filename}</h3>
        <span className={`px-3 py-1 rounded-full text-xs font-semibold whitespace-nowrap ${riskColors[report.risk_level as keyof typeof riskColors]}`}>
          {report.risk_level}
        </span>
      </div>
      
      <p className="text-sm text-gray-500 mb-4">
        {new Date(report.upload_date).toLocaleString()}
      </p>
      
      <div className="space-y-3 pt-3 border-t border-gray-100">
        {report.parameters?.slice(0, 3).map((param, index) => (
          <div key={index} className="flex justify-between text-sm">
            <span className="text-gray-500">{param.name}:</span>
            <span className={`font-semibold ${param.is_abnormal ? 'text-red-600' : 'text-gray-900'}`}>
              {param.value} {param.unit}
            </span>
          </div>
        ))}
      </div>
    </div>
  )
}

export default ReportCard
