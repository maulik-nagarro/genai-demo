import json
import faiss

from embed import embed, QUERY_PREFIX

class Retriever:
    def __init__(self, index_path="index/faiss.index", chunks_path="data/chunks.json"):
        self.index = faiss.read_index(index_path)
        with open(chunks_path, encoding="utf-8") as f:
            self.chunks = json.load(f)

    def search(self, question, k=5):
        q_vac = embed([QUERY_PREFIX + question])
        scores, ids =self.index.search(q_vac, k)

        results = []
        for score, i in zip(scores[0], ids[0]):
            chunk = dict(self.chunks[i])
            chunk["score"] = float(score)
            results.append(chunk)
        return results