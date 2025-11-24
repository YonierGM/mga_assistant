import React from 'react'
import Wizard from './components/Wizard'
import './styles.css'

export default function App(){
  return (
    <div className="app-root">
      <header className="app-header">MGA Assistant</header>
      <main className="app-main">
        <Wizard />
      </main>
    </div>
  )
}
