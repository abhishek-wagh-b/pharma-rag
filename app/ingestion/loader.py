import json
from app.ingestion.chunker import chunk_text
from app.ingestion.embedder import get_embedding
from app.ingestion.indexer import add_to_index

def ingest():
    with open("data/documents.json") as f:
        docs = json.load(f)

    for doc in docs:
        chunks = chunk_text(doc["content"])

        for i, chunk in enumerate(chunks):
            emb = get_embedding(chunk)

            metadata = {
                "doc_id": doc["doc_id"],
                "chunk_id": f"{doc['doc_id']}#c{i}",
                "text": chunk,
                "module": doc["module"],
                "submodule": doc["submodule"],
                "status": doc["status"],
                "version": doc["version"],
                "effective_date": doc["effective_date"],
                "title": doc["title"]
            }

            add_to_index(emb, metadata)