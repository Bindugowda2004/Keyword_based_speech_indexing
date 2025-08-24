const API = import.meta.env.VITE_API || 'http://localhost:8000'

export async function uploadFile(file){
  const fd = new FormData(); fd.append('file', file)
  const res = await fetch(`${API}/upload`, { method:'POST', body: fd })
  if(!res.ok) throw new Error('upload failed')
  return res.json()
}

export async function transcribe(file_id, index_name='default'){
  const res = await fetch(`${API}/transcribe`, {
    method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({ file_id, index_name })
  })
  if(!res.ok) throw new Error('transcribe failed')
  return res.json()
}

export async function search(query, index_name='default', k=8){
  const res = await fetch(`${API}/search`, {
    method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({ query, index_name, k })
  })
  if(!res.ok) throw new Error('search failed')
  return res.json()
}

export async function fetchTranscript(tid){
  const res = await fetch(`${API}/transcript/${tid}`)
  if(!res.ok) throw new Error('not found')
  return res.json()
}
