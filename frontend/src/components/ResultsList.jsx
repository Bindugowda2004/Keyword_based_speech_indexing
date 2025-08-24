import React from 'react'

export default function ResultsList({ hits, onJump }){
  if(!hits?.length) return null
  return (
    <div className="bg-white shadow rounded-2xl p-4 space-y-3">
      <h3 className="font-semibold">Results</h3>
      <ul className="divide-y">
        {hits.map((h,i)=> (
          <li key={i} className="py-3 flex items-start gap-3">
            <div className="text-xs text-slate-500 w-24">{h.t0.toFixed(1)}s–{h.t1.toFixed(1)}s</div>
            <div className="flex-1">
              <div className="text-sm">{h.snippet}</div>
              <button onClick={()=>onJump(h.t0)} className="text-xs mt-1 underline">Jump</button>
            </div>
            <div className="text-xs text-slate-400">{h.score.toFixed(3)}</div>
          </li>
        ))}
      </ul>
    </div>
  )
}
