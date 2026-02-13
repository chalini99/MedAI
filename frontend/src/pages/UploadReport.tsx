import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { uploadReport } from '../services/api'
import DropZone from '../components/DropZone'

const UploadReport = () => {
  const [isDragging, setIsDragging] = useState(false)
  const [isUploading, setIsUploading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const navigate = useNavigate()

  const handleFileSelect = async (file: File) => {
    setIsUploading(true)
    setError(null)
    
    try {
      const response = await uploadReport(file)
      navigate(`/reports/${response.id}`)
    } catch (err) {
      setError('Failed to upload report. Please try again.')
      console.error('Upload error:', err)
    } finally {
      setIsUploading(false)
    }
  }

  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Upload Report</h1>
        <p className="text-gray-500 mt-1">Upload your medical report for analysis</p>
      </div>
      
      <div className="max-w-2xl mx-auto">
        <div className="bg-white rounded-xl shadow-sm p-8">
          <DropZone
            onFileSelect={handleFileSelect}
            isDragging={isDragging}
            setIsDragging={setIsDragging}
            isUploading={isUploading}
          />
          
          {error && (
            <div className="mt-6 p-4 bg-red-50 border border-red-200 rounded-lg text-red-700">
              {error}
            </div>
          )}
          
          {isUploading && (
            <div className="mt-6 text-center text-gray-600">
              <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
              <p className="mt-2 font-medium">Uploading and processing...</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default UploadReport
