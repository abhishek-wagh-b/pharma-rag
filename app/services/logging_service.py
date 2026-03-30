import json
from datetime import datetime
from app.db.session import SessionLocal
from app.db.models import QueryLog


def log_query(query, filters, retrieved_chunks, response):
    db = SessionLocal()
    try:
        docs = [
            {"doc_id": c.get("doc_id"), "chunk_id": c.get("chunk_id"), "title": c.get("title")}
            for c in retrieved_chunks
        ]

        log = QueryLog(
            query=query,
            retrieved_docs=json.dumps(docs),
            response=json.dumps(response),
            created_at=datetime.utcnow()
        )

        db.add(log)
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
