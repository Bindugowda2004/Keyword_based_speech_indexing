import React, {useState} from 'react'
import { uploadFile, transcribe } from '../lib/api'

export default function UploadCard({ onReady }){
  const [file, setFile] = useState(null)
  const [status, setStatus] = useState('')
  const [indexName, setIndexName] = useState('default')

  const handleGo = async () => {
    if(!file) return
    setStatus('Uploading…')
    const up = await uploadFile(file)
    setStatus('Transcribing & indexing… (this may take a bit)')
    await transcribe(up.file_id, indexName)
    setStatus('Done!')
    onReady({ file_id: up.file_id, index_name: indexName, playback_url: up.playback_url })
  }

  return (
    <div className="bg-white shadow rounded-2xl p-6 space-y-4">
      <h2 className="text-xl font-semibold">Upload & Build Index</h2>
      <input type="file" accept="audio/*,video/*" onChange={e=>setFile(e.target.files[0])} />
      <input className="border rounded px-2 py-1" value={indexName} onChange={e=>setIndexName(e.target.value)} placeholder="index name"/>
      <button onClick={handleGo} className="px-4 py-2 bg-black text-white rounded-xl">Start</button>
      <p className="text-sm text-slate-500">{status}</p>
    </div>
  )
}
