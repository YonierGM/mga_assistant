import React, {useState} from 'react'
import ChatSidebar from './ChatSidebar'

export default function Wizard(){
  const [step, setStep] = useState(1)
  return (
    <div className="wizard">
      <div className="wizard-main">
        {step===1 && <section><h2>1. Identificación</h2>
          <p>Formulario: problema central, causas, población afectada.</p></section>}
        {step===2 && <section><h2>2. Preparación</h2></section>}
        {step===3 && <section><h2>3. Evaluación</h2></section>}
        <div className="wizard-actions">
          <button onClick={()=>setStep(Math.max(1, step-1))}>Atrás</button>
          <button onClick={()=>setStep(Math.min(3, step+1))}>Siguiente</button>
        </div>
      </div>
      <ChatSidebar />
    </div>
  )
}
