from pathlib import Path
import numpy as np, faiss
from sentence_transformers import SentenceTransformer
from typing import Dict, List, Tuple
from settings import CFG, TRANSCRIPTS, INDICES
from utils import load_json, chunk_with_context

class TextIndex:
    def __init__(self, name: str):
        self.name = name
        self.meta_path = INDICES / f"{name}.meta.json"
        self.index_path = INDICES / f"{name}.faiss"
        self.embed = SentenceTransformer(CFG.embedding_model)
        self.index = None
        self.meta: List[Dict] = []

    def build_from_transcript(self, transcript_id: str):
        t = load_json(TRANSCRIPTS / f"{transcript_id}.json")
        text = t["full_text"]
        spans = list(chunk_with_context(text, CFG.max_chunk_chars, CFG.chunk_overlap_chars))

        words = t["words"]
        char_cursor = 0
        word_times = []
        for w in words:
            token = w["word"]
            word_times.append((char_cursor, w["start"], w["end"]))
            char_cursor += len(token)

        def span_to_time(i0:int, i1:int) -> Tuple[float,float]:
            starts = [wt for wt in word_times if wt[0] >= i0]
            ends = [wt for wt in word_times if wt[0] <= i1]
            t0 = starts[0][1] if starts else 0.0
            t1 = ends[-1][2] if ends else t.get("duration", 0.0)
            if t1 < t0: t1 = t0 + 2.0
            return (t0, t1)

        texts = []
        metas = []
        for (i0,i1,chunk) in spans:
            t0,t1 = span_to_time(i0,i1)
            texts.append(chunk)
            metas.append({"transcript": transcript_id, "t0": t0, "t1": t1, "i0": i0, "i1": i1})

        X = self.embed.encode(texts, normalize_embeddings=True)
        self.index = faiss.IndexFlatIP(X.shape[1])
        self.index.add(np.array(X, dtype=np.float32))
        self.meta = metas
        faiss.write_index(self.index, str(self.index_path))
        import json
        (self.meta_path).write_text(json.dumps(self.meta, ensure_ascii=False, indent=2), encoding="utf-8")

    def load(self):
        import json
        self.index = faiss.read_index(str(self.index_path))
        self.meta = json.loads(self.meta_path.read_text(encoding="utf-8"))

    def search(self, query: str, k: int = 10):
        if self.index is None:
            self.load()
        q = self.embed.encode([query], normalize_embeddings=True).astype("float32")
        D, I = self.index.search(q, k)
        return [(float(D[0][i]), self.meta[int(I[0][i])]) for i in range(len(I[0])) if int(I[0][i]) != -1]
