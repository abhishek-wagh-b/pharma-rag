import json
from app.ingestion.loader import ingest
from app.services.retrieval_service import retrieve
from app.services.rag_service import generate_answer
from app.db.session import init_db


def compute_metrics():
    init_db()
    ingest()
    with open("data/question_bank.json", "r", encoding="utf-8") as f:
        questions = json.load(f)

    total = len(questions)
    aa_score = 0.0
    hr = 0.0
    recall5 = 0.0
    cp = 0.0

    for q in questions:
        query_text = q["query"]
        filters = q.get("filters", {})
        expected_docs = q.get("expected_docs", [])
        should_refuse = q.get("insufficient", False)

        retrieval = retrieve(query_text, filters)
        chunks = retrieval.get("chunks", [])
        suggestions = retrieval.get("suggestions", [])
        response = generate_answer(query_text, chunks, suggestions=suggestions)

        cited_doc_ids = [c["doc_id"] for c in response.get("citations", [])]

        # Answer accuracy
        if should_refuse:
            if response["answer"].startswith("Insufficient"):
                aa_score += 1.0
        else:
            if any(doc in cited_doc_ids for doc in expected_docs):
                aa_score += 1.0

        # Recall@5 (top 5 retrieved docs via citations)
        if expected_docs:
            if any(doc in cited_doc_ids for doc in expected_docs):
                recall5 += 1.0

        # Hallucination rate: a confident answer with no expected doc in citations = hallucination
        if should_refuse:
            # no hallucination when refused
            pass
        else:
            if not expected_docs:
                # undefined expected docs, treat as no halluc in this test dataset
                pass
            else:
                if not any(doc in cited_doc_ids for doc in expected_docs):
                    hr += 1.0

        # Citation precision
        if expected_docs:
            if cited_doc_ids:
                if any(doc in cited_doc_ids for doc in expected_docs):
                    cp += 1.0

    aa = aa_score / total * 100.0
    hr_rate = hr / total * 100.0
    recall_rate = recall5 / total * 100.0
    cp_rate = cp / total * 100.0

    results = {
        "total_questions": total,
        "Answer Accuracy (%)": aa,
        "Hallucination Rate (%)": hr_rate,
        "Retrieval Recall@5 (%)": recall_rate,
        "Citation Precision (%)": cp_rate,
    }

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    compute_metrics()
