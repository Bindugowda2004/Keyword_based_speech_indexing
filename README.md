# Keyword Speech Indexer (FastAPI + Whisper + FAISS + React)

## Prerequisites
- FFmpeg installed and on PATH (`ffmpeg`, `ffprobe`)
- Python 3.11+
- (Optional) NVIDIA GPU for faster-whisper

## Run Backend
```
cd backend
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

## Run Frontend
```
cd frontend
npm i
npm run dev
```
Open http://localhost:5173 (UI) and ensure API at http://localhost:8000.

## Docker (One Command)
```
cd deploy
docker compose up --build
```
- UI: http://localhost:5173
- API docs: http://localhost:8000/docs

## Usage
1) Upload an audio/video file in the UI.
2) Click Start — ASR + indexing runs.
3) Search your keywords; click Jump to play from the hit timestamp.
