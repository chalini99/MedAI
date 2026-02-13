interface Alert {
  message: string
  severity: 'critical' | 'warning' | 'info'
  reportId: string
}

interface HealthAlertProps {
  alert: Alert
}

const HealthAlert = ({ alert }: HealthAlertProps) => {
  const severityClasses = {
    critical: 'bg-red-50 border-red-200 text-red-800 border-l-4',
    warning: 'bg-yellow-50 border-yellow-200 text-yellow-800 border-l-4',
    info: 'bg-blue-50 border-blue-200 text-blue-800 border-l-4'
  }

  return (
    <div className={`p-4 rounded-lg ${severityClasses[alert.severity]}`}>
      <p className="text-sm font-medium leading-relaxed">{alert.message}</p>
    </div>
  )
}

export default HealthAlert
