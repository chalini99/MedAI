import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { ArrowLeft, Download, Share2, AlertCircle, CheckCircle } from 'lucide-react'

interface Report {
  id: string
  filename: string
  upload_date: string
  summary: string
  risk_level: string
  parameters: Array<{
    name: string
    value: string
    unit: string
    is_abnormal: boolean
  }>
  recommendations: string[]
}

const ReportDetails = () => {
  const { id } = useParams()
  const navigate = useNavigate()
  const [report, setReport] = useState<Report | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const fetchReport = async () => {
      try {
        const response = await fetch(`http://127.0.0.1:8000/reports/${id}`)
        
        if (!response.ok) {
          throw new Error('Failed to fetch report')
        }
        
        const data = await response.json()
        setReport(data)
      } catch (err) {
        setError('Failed to load report details')
        console.error('Error fetching report:', err)
      } finally {
        setLoading(false)
      }
    }

    if (id) {
      fetchReport()
    }
  }, [id])

  if (loading) {
    return (
      <div className="p-8 max-w-4xl mx-auto">
        <div className="flex items-center justify-center h-64">
          <div className="text-gray-500">Loading report...</div>
        </div>
      </div>
    )
  }

  if (error || !report) {
    return (
      <div className="p-8 max-w-4xl mx-auto">
        <button
          onClick={() => navigate('/upload')}
          className="flex items-center gap-2 text-blue-600 hover:text-blue-700 mb-8 font-medium"
        >
          <ArrowLeft size={20} />
          Back to Upload
        </button>
        <div className="bg-red-50 border border-red-200 rounded-xl p-6 text-red-700">
          {error}
        </div>
      </div>
    )
  }

  const getRiskColor = (level: string) => {
    switch (level) {
      case 'High':
        return 'bg-red-100 text-red-700 border-red-300'
      case 'Moderate':
        return 'bg-yellow-100 text-yellow-700 border-yellow-300'
      case 'Low':
        return 'bg-green-100 text-green-700 border-green-300'
      default:
        return 'bg-gray-100 text-gray-700 border-gray-300'
    }
  }

  const getParameterColor = (isAbnormal: boolean) => {
    return isAbnormal
      ? 'bg-red-50 border-red-200'
      : 'bg-green-50 border-green-200'
  }

  return (
    <div className="p-8 max-w-4xl mx-auto space-y-8">
      {/* Header with Back Button */}
      <div>
        <button
          onClick={() => navigate('/reports')}
          className="flex items-center gap-2 text-blue-600 hover:text-blue-700 mb-6 font-medium"
        >
          <ArrowLeft size={20} />
          Back to Reports
        </button>

        <div className="flex justify-between items-start mb-6">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">{report.filename}</h1>
            <p className="text-gray-500 mt-2">
              Uploaded on {new Date(report.upload_date).toLocaleString()}
            </p>
          </div>

          <div className="flex gap-3">
            <button className="flex items-center gap-2 px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50 text-gray-700 font-medium">
              <Download size={18} />
              Download
            </button>
            <button className="flex items-center gap-2 px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50 text-gray-700 font-medium">
              <Share2 size={18} />
              Share
            </button>
          </div>
        </div>
      </div>

      {/* Risk Level Badge */}
      <div className={`border rounded-xl p-6 ${getRiskColor(report.risk_level)}`}>
        <div className="flex items-center gap-3">
          {report.risk_level === 'High' ? (
            <AlertCircle size={24} className="flex-shrink-0" />
          ) : (
            <CheckCircle size={24} className="flex-shrink-0" />
          )}
          <div>
            <p className="text-sm font-semibold opacity-75">Overall Risk Level</p>
            <p className="text-2xl font-bold">{report.risk_level}</p>
          </div>
        </div>
      </div>

      {/* Summary Section */}
      <div className="bg-white rounded-xl shadow-sm p-6">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Summary</h2>
        <p className="text-gray-700 leading-relaxed">{report.summary}</p>
      </div>

      {/* Test Results */}
      <div className="bg-white rounded-xl shadow-sm p-6">
        <h2 className="text-xl font-semibold text-gray-900 mb-6">Test Results</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {report.parameters.map((param, index) => (
            <div
              key={index}
              className={`border rounded-lg p-4 ${getParameterColor(param.is_abnormal)}`}
            >
              <div className="flex justify-between items-start mb-3">
                <h3 className="font-semibold text-gray-900">{param.name}</h3>
                <span className={`px-2 py-1 rounded text-xs font-semibold ${
                  param.is_abnormal
                    ? 'bg-red-200 text-red-700'
                    : 'bg-green-200 text-green-700'
                }`}>
                  {param.is_abnormal ? 'Abnormal' : 'Normal'}
                </span>
              </div>
              <div className="space-y-2">
                <div>
                  <p className="text-sm text-gray-600">Result</p>
                  <p className="text-2xl font-bold text-gray-900">{param.value} <span className="text-sm font-normal">{param.unit}</span></p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Recommendations */}
      {report.recommendations && report.recommendations.length > 0 && (
        <div className="bg-white rounded-xl shadow-sm p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Health Recommendations</h2>
          <div className="space-y-3">
            {report.recommendations.map((rec, index) => (
              <div key={index} className="flex gap-3 p-4 bg-blue-50 border border-blue-200 rounded-lg">
                <div className="flex-shrink-0 mt-1">
                  <CheckCircle size={20} className="text-blue-600" />
                </div>
                <p className="text-gray-700">{rec}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Action Buttons */}
      <div className="flex gap-4 justify-center pb-8">
        <button
          onClick={() => navigate('/upload')}
          className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 font-semibold transition-colors"
        >
          Upload Another Report
        </button>
        <button
          onClick={() => navigate('/reports')}
          className="px-6 py-3 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 font-semibold transition-colors"
        >
          View All Reports
        </button>
      </div>
    </div>
  )
}

export default ReportDetails
