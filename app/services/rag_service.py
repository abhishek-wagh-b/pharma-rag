def generate_answer(query, chunks, suggestions=None):
    if not chunks:
        return {
            "answer": "Insufficient evidence in approved documents",
            "citations": [],
            "suggestions": suggestions or []
        }

    context = "\n".join([c["text"] for c in chunks])

    return {
        "answer": context[:300],
        "citations": [
            {
                "doc_id": c["doc_id"],
                "chunk_id": c["chunk_id"],
                "snippet": c["text"][:120]
            }
            for c in chunks
        ],
        "suggestions": suggestions or []
    }