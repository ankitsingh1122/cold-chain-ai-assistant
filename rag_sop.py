import numpy as np

SOP_DOCS = [
    ("SOP-PHARMA-01", "Vaccines & Pharma (2C-8C): If temp exceeds 8C for >15 min, activate emergency cooling, alert QA, reroute to nearest cold hub within 30 km, and quarantine batch."),
    ("SOP-FROZEN-02", "Frozen Cargo (-22C to -18C): Above -18C verify door seals and compressor; above -15C escalate dispatch for backup reefer transfer."),
    ("SOP-DAIRY-03", "Chilled Dairy (0C-4C): Between 4C-6C inspect airflow vents and lower setpoint; above 6C for 30+ min requires spoilage inspection."),
    ("SOP-WEATHER-04", "Extreme Ambient Heat (>38C): Pre-cool trailers 2 hours before loading and cap door-open duration under 90 seconds."),
]

class SOPRetriever:
    def __init__(self):
        self._index, self._model = None, None
        try:
            import faiss
            from sentence_transformers import SentenceTransformer
            self._model = SentenceTransformer("all-MiniLM-L6-v2")
            vecs = np.asarray(self._model.encode([t for _, t in SOP_DOCS], normalize_embeddings=True), dtype="float32")
            self._index = faiss.IndexFlatIP(vecs.shape[1])
            self._index.add(vecs)
        except Exception:
            pass

    def retrieve(self, query, top_k=2):
        if self._index is not None and self._model is not None:
            q = np.asarray(self._model.encode([query], normalize_embeddings=True), dtype="float32")
            scores, idxs = self._index.search(q, top_k)
            return [{"sop_id": SOP_DOCS[int(i)][0], "score": round(float(s), 4), "text": SOP_DOCS[int(i)][1]} for s, i in zip(scores[0], idxs[0]) if i >= 0]
        q_tok = set(query.lower().split())
        ranked = sorted(((len(q_tok & set(t.lower().split())), sid, t) for sid, t in SOP_DOCS), reverse=True)
        return [{"sop_id": sid, "score": float(sc), "text": t} for sc, sid, t in ranked[:top_k]]
