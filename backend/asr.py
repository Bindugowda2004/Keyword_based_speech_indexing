from faster_whisper import WhisperModel
from pathlib import Path
from typing import Dict, List
from settings import CFG, TRANSCRIPTS
from utils import save_json, clean_text

_model = None

def get_model():
    global _model
    if _model is None:
        _model = WhisperModel(CFG.whisper_model, compute_type=CFG.compute_type)
    return _model

def transcribe_media(in_path: Path, out_id: str) -> Dict:
    model = get_model()
    segments, info = model.transcribe(str(in_path), word_timestamps=True)

    words = []
    segs = []
    full_text_parts = []

    for seg in segments:
        segs.append({
            "id": seg.id,
            "start": seg.start,
            "end": seg.end,
            "text": seg.text,
        })
        full_text_parts.append(seg.text)
        for w in seg.words or []:
            words.append({
                "word": w.word,
                "start": w.start,
                "end": w.end,
            })

    transcript = {
        "language": info.language,
        "duration": info.duration,
        "segments": segs,
        "words": words,
        "full_text": clean_text(" ".join(full_text_parts)),
    }

    out_path = TRANSCRIPTS / f"{out_id}.json"
    save_json(out_path, transcript)
    return transcript
