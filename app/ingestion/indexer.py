import faiss
import numpy as np

index = faiss.IndexFlatL2(384)
chunk_store = []

def add_to_index(embedding, metadata):
    index.add(np.array([embedding]).astype("float32"))
    chunk_store.append(metadata)

def search(query_embedding, k=10):
    if len(chunk_store) == 0:
        return []

    D, I = index.search(np.array([query_embedding]).astype("float32"), k)

    results = []
    for i in I[0]:
        if i < len(chunk_store):
            results.append(chunk_store[i])

    return results