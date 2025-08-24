import React, {useState} from 'react'
import { search } from '../lib/api'

export default function SearchPanel({ indexName, onResults }){
  const [q,setQ] = useState('')
  const [loading,setLoading] = useState(false)

  const go = async () => {
    setLoading(true)
    const r = await search(q, indexName)
    onResults(r.hits)
    setLoading(false)
  }

  return (
    <div className="bg-white shadow rounded-2xl p-6 space-y-3">
      <div className="flex gap-2">
        <input value={q} onChange={e=>setQ(e.target.value)} className="flex-1 border rounded px-3 py-2" placeholder="Search keywords (e.g., 'neural networks')"/>
        <button onClick={go} className="px-4 py-2 bg-black text-white rounded-xl">{loading? 'Searching…':'Search'}</button>
      </div>
      <p className="text-xs text-slate-500">Semantic search over transcript chunks with precise timestamps.</p>
    </div>
  )
}
