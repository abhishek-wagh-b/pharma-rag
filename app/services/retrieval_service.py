from app.ingestion.indexer import chunk_store, search
from app.ingestion.embedder import get_embedding
from app.services.governance_service import apply_governance


def retrieve(query, filters):
    if not chunk_store:
        return {"chunks": [], "suggestions": []}

    embedding = get_embedding(query)
    results = search(embedding, k=10)

    if not results:
        return {"chunks": [], "suggestions": []}

    governed = apply_governance(results, filters)
    if governed:
        return {"chunks": governed[:5], "suggestions": []}

    # No approved/latest matches; return top-2 closest suggestions
    suggestion_items = [
        {"doc_id": r.get("doc_id"), "title": r.get("title"), "chunk_id": r.get("chunk_id")}
        for r in results[:2]
    ]

    return {"chunks": [], "suggestions": suggestion_items}