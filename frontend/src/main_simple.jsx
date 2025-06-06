import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'

function SimpleApp() {
  return (
    <div style={{padding: '20px'}}>
      <h1>PlantUMLMCP Test</h1>
      <p>If you can see this, React is working!</p>
    </div>
  )
}

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <SimpleApp />
  </StrictMode>,
)
