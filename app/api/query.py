from fastapi import APIRouter
from app.services.retrieval_service import retrieve
from app.services.rag_service import generate_answer
from app.services.logging_service import log_query

router = APIRouter()

@router.post("/query")
def query(payload: dict):
    query_text = payload["query"]
    filters = payload.get("filters", {})

    retrieval = retrieve(query_text, filters)
    chunks = retrieval.get("chunks", [])
    suggestions = retrieval.get("suggestions", [])

    response = generate_answer(query_text, chunks, suggestions=suggestions)

    log_query(query_text, filters, chunks, response)

    return response