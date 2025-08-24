import React, {useState} from 'react'
import UploadCard from './components/UploadCard'
import SearchPanel from './components/SearchPanel'
import ResultsList from './components/ResultsList'
import AudioPlayer from './components/AudioPlayer'

export default function App(){
  const [ctx, setCtx] = useState(null)
  const [hits, setHits] = useState([])
  const player = AudioPlayer()

  const onReady = ({file_id, index_name, playback_url}) => {
    setCtx({file_id, index_name, playback_url})
    player.attach(playback_url)
  }

  return (
    <div className="max-w-5xl mx-auto p-6 space-y-6">
      <h1 className="text-3xl font-bold">Keyword Speech Indexer</h1>
      <UploadCard onReady={onReady} />
      {ctx && <SearchPanel indexName={ctx.index_name} onResults={setHits} />}
      {player.UI}
      <ResultsList hits={hits} onJump={(t)=>player.seek(t)} />
      <footer className="text-xs text-slate-400">Local-first • Whisper + FAISS • React UI</footer>
    </div>
  )
}
