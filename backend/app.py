from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import uuid
from typing import List
from faster_whisper import WhisperModel

from settings import UPLOADS, TRANSCRIPTS
from schemas import UploadResponse, TranscribeRequest, SearchRequest, SearchResponse, SearchHit
from asr import transcribe_media
from search import ensure_index
from utils import load_json

model = WhisperModel("base")
app = FastAPI(title="Keyword Speech Indexer")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve uploaded media files for playback
app.mount('/static', StaticFiles(directory=str(UPLOADS), html=False), name='static')

@app.post("/upload", response_model=UploadResponse)
async def upload(file: UploadFile = File(...)):
    ext = Path(file.filename).suffix.lower()
    file_id = str(uuid.uuid4())
    out = UPLOADS / f"{file_id}{ext}"
    content = await file.read()
    out.write_bytes(content)
    return UploadResponse(file_id=file_id, original_name=file.filename, ext=ext, playback_url=f"/static/{file_id}{ext}")

@app.post("/transcribe")
async def transcribe(req: TranscribeRequest):
    in_candidates = list(UPLOADS.glob(f"{req.file_id}.*"))
    if not in_candidates:
        raise HTTPException(404, "file not found; upload first")
    media_path = in_candidates[0]

    tpath = TRANSCRIPTS / f"{req.file_id}.json"
    if not tpath.exists():
        transcribe_media(media_path, req.file_id)

    ti = ensure_index(req.index_name, req.file_id)
    return {"status": "ok", "transcript_id": req.file_id, "index_name": req.index_name}

@app.post("/search", response_model=SearchResponse)
async def search(req: SearchRequest):
    ti = ensure_index(req.index_name, None)
    res = ti.search(req.query, req.k)
    t = load_json(TRANSCRIPTS / f"{ti.meta[0]['transcript']}.json") if ti.meta else {"full_text":""}
    full = t.get("full_text", "")

    hits: List[SearchHit] = []
    for score, meta in res:
        snippet = full[max(0, meta["i0"]-60):min(len(full), meta["i1"]+60)]
        hits.append(SearchHit(score=score, snippet=snippet, **meta))
    return SearchResponse(hits=hits)

@app.get("/transcript/{tid}")
async def get_transcript(tid: str):
    tpath = TRANSCRIPTS / f"{tid}.json"
    if not tpath.exists():
        raise HTTPException(404, "transcript not found")
    return load_json(tpath)
