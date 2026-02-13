import { NavLink } from 'react-router-dom'
import { LayoutDashboard, Upload, FileText, TrendingUp } from 'lucide-react'

const Sidebar = () => {
  const navItems = [
    { path: '/', icon: LayoutDashboard, label: 'Dashboard' },
    { path: '/upload', icon: Upload, label: 'Upload Report' },
    { path: '/reports', icon: FileText, label: 'My Reports' },
    { path: '/trends', icon: TrendingUp, label: 'Health Trends' }
  ]

  return (
    <aside className="w-60 bg-white border-r border-gray-200 fixed h-full">
      <div className="p-6 border-b border-gray-100">
        <h1 className="text-2xl font-bold text-blue-600">HealthInsight AI</h1>
        <p className="text-xs text-gray-500 mt-1">Health Analytics Dashboard</p>
      </div>
      <nav className="mt-4 px-3">
        {navItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) =>
              `flex items-center px-4 py-3 mb-1 text-gray-700 rounded-lg transition-all ${
                isActive 
                  ? 'bg-blue-50 text-blue-600 font-medium' 
                  : 'hover:bg-gray-50 hover:text-gray-900'
              }`
            }
          >
            <item.icon className="w-5 h-5 mr-3" />
            <span>{item.label}</span>
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}

export default Sidebar
