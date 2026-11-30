import json
import time
import urllib.request

import numpy as np

OLLAMA_URL="http://localhost:11434/api/embed"
MODEL = "nomic-embed-text"
DOC_PREFIX = "search_document: "
QUERY_PREFIX = "search_query: "

def embed(texts):
    body = json.dumps({
        "model": MODEL,
        "input": texts
    }).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=body,
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request) as response:
        vectors = np.array(json.loads(response.read())["embeddings"], dtype="float32")
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)

if __name__ == "__main__":
    IN_FILE = "data/chunks.json"
    OUT_FILE = "data/embeddings.npy"
    BATCH_SIZE = 32

    with open(IN_FILE, encoding="utf-8") as f:
        chunks = json.load(f)

    texts = [DOC_PREFIX + c["text"] for c in chunks]

    start = time.time()
    all_vectors = []
    for i in range(0, len(texts), BATCH_SIZE):
        batch = texts[i:i + BATCH_SIZE]
        all_vectors.append(embed(batch))
        print(f"embedded {min(i + BATCH_SIZE, len(texts))}/{len(texts)}")

    vectors = np.vstack(all_vectors)
    np.save(OUT_FILE, vectors)

    print(f"\nShape: {vectors.shape}")
    print(f"Time: {time.time() - start:1f} s")
    print(f"Saved to {OUT_FILE}")