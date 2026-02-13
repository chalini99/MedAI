import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      '/upload': 'http://localhost:8000',
      '/reports': 'http://localhost:8000',
      '/dashboard-stats': 'http://localhost:8000',
      '/trends': 'http://localhost:8000'
    }
  }
})
