import React, {useState} from 'react'

export default function ChatSidebar(){
  const [q, setQ] = useState('')
  const [history, setHistory] = useState([])

  async function ask(){
    if(!q) return
    const res = await fetch('/api/ai/query', {method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({q})})
    const data = await res.json()
    setHistory(h=>[{q, a: data.answer||data},{...h}])
    setQ('')
  }

  return (
    <aside className="chat">
      <h3>Asistente MGA</h3>
      <div className="chat-history">
        {history.map((m,i)=> (
          <div key={i}><b>Q:</b> {m.q}<br/><b>A:</b> {JSON.stringify(m.a).slice(0,200)}...</div>
        ))}
      </div>
      <div className="chat-input">
        <input value={q} onChange={e=>setQ(e.target.value)} placeholder="¿Qué necesita saber?" />
        <button onClick={ask}>Preguntar</button>
      </div>
    </aside>
  )
}
