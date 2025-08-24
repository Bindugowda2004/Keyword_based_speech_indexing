import re, json
from pathlib import Path
from typing import List, Dict

WORD_RE = re.compile(r"\w+(['-]\w+)?", re.UNICODE)

def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text

def save_json(path: Path, obj: Dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")

def load_json(path: Path) -> Dict:
    return json.loads(path.read_text(encoding="utf-8"))

def chunk_with_context(full_text: str, max_chars: int, overlap: int):
    i = 0
    n = len(full_text)
    while i < n:
        j = min(i + max_chars, n)
        chunk = full_text[i:j]
        yield (i, j, chunk)
        i = j - overlap
        if i < 0: i = 0
