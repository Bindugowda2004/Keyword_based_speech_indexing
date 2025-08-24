from typing import List, Dict
from indexer import TextIndex
from settings import INDICES

_indices = {}

def get_index(name: str) -> TextIndex:
    if name not in _indices:
        _indices[name] = TextIndex(name)
    return _indices[name]

def ensure_index(index_name: str, transcript_id: str | None):
    ti = get_index(index_name)
    if not (INDICES / f"{index_name}.faiss").exists():
        if not transcript_id:
            raise RuntimeError("Index not found and no transcript_id provided to build it.")
        ti.build_from_transcript(transcript_id)
    else:
        ti.load()
    return ti
