from pathlib import Path
from pydantic import BaseModel

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
UPLOADS = DATA / "uploads"
TRANSCRIPTS = DATA / "transcriptions"
INDICES = DATA / "indices"

UPLOADS.mkdir(parents=True, exist_ok=True)
TRANSCRIPTS.mkdir(parents=True, exist_ok=True)
INDICES.mkdir(parents=True, exist_ok=True)

class Config(BaseModel):
    whisper_model: str = "large-v3"   # or "medium"/"small" for CPU-only
    compute_type: str = "auto"        # "auto", "float16", or "int8"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    max_chunk_chars: int = 500
    chunk_overlap_chars: int = 50

CFG = Config()
