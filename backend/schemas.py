from pydantic import BaseModel
from typing import List, Optional

class UploadResponse(BaseModel):
    file_id: str
    original_name: str
    ext: str
    playback_url: str

class TranscribeRequest(BaseModel):
    file_id: str
    index_name: str = "default"

class SearchRequest(BaseModel):
    index_name: str = "default"
    query: str
    k: int = 8

class SearchHit(BaseModel):
    score: float
    transcript: str
    t0: float
    t1: float
    i0: int
    i1: int
    snippet: str

class SearchResponse(BaseModel):
    hits: List[SearchHit]
