import React, {useRef, useState} from 'react'

export default function AudioPlayer(){
  const ref = useRef()
  const [src, setSrc] = useState(null)
  const [ready, setReady] = useState(false)

  function attach(url){
    setSrc((import.meta.env.VITE_API || 'http://localhost:8000') + url)
  }
  function seek(t){ if(ref.current){ ref.current.currentTime = t; ref.current.play() } }

  return { UI: (
    <div className="bg-white shadow rounded-2xl p-4">
      <audio ref={ref} src={src} controls className="w-full" onCanPlay={()=>setReady(true)} />
      {!ready && <p className="text-xs text-slate-500">Load a file to enable playback</p>}
    </div>
  ), attach, seek }
}
