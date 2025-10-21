import React from 'react'
import { createRoot } from 'react-dom/client'

/**
 * Template para montar componentes React gerados.
 * Substitua <GeneratedComponent /> pelo componente gerado.
 */
function App() {
  return (
    <div style={{ padding: '24px' }}>
      <h1>React Component Eval</h1>
      {/* <GeneratedComponent /> */}
    </div>
  )
}

const root = createRoot(document.getElementById('root')!)
root.render(<App />)
