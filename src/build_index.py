import os
import faiss
import numpy as np

IN_FILE = "data/embeddings.npy"
OUT_FILE = "index/faiss.index"

vectors = np.load(IN_FILE).astype("float32")
dim = vectors.shape[1]

index = faiss.IndexFlatIP(dim)
index.add(vectors)

os.makedirs("index", exist_ok=True)
faiss.write_index(index, OUT_FILE)

print("Dimension:", dim)
print("Vectors in index:", index.ntotal)
print("Saved to", OUT_FILE)