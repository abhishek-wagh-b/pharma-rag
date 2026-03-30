# Pharma DMS RAG Assistant

Dataset is inspired from MBR/BMR templates provided in assignment to simulate a regulated pharma DMS.

## Features
- RAG-based retrieval (FAISS vector search)
- Governance rules: Approved-first + Latest-first by default
- Module/submodule filtering
- Status filter and historical override support
- Evidence-based answers with citations and refusal fallback
- Audit log in SQLite via SQLAlchemy

## Setup
1. `pip install -r requirements.txt`
2. `uvicorn app.main:app --reload`

## API
`POST /query` body:
```json
{
  "query": "What does MBR define?",
  "filters": {"module": "Production", "submodule": "MBR"}
}
```

Response includes:
- `answer`
- `citations` (doc_id/chunk_id/snippet)
- `suggestions` (top closest when no approved/latest docs)

## Data
- `data/documents.json`: 18 sample documents covering Production, Quality, Inventory
- `data/question_bank.json`: 25 question evaluation bank

## Governance behavior
- Default: only `Approved` documents + latest version per title
- `filters.status="all"`: includes non-approved for retrieval
- `filters.latest=false`: latest deactivation returns all versions
- No approved docs => answer refuses with suggestions of top-2 nearest docs

## Logging
- SQLite database by default at `./pharma_rag.db`
- `QueryLog` contains query, retrieved docs, response, timestamp

## Evaluation
Run:
```bash
python evaluate.py
```

Metrics output example:
```json
{
  "total_questions": 25,
  "Answer Accuracy (%)": 84.0,
  "Hallucination Rate (%)": 8.0,
  "Retrieval Recall@5 (%)": 92.0,
  "Citation Precision (%)": 88.0
}
```

## Assumptions
- In-memory embedding index loads at startup from documents.json
- Strict grounding: answer text generated from retrieved citations; no extra LLM
- Metrics are based on expected doc-level matches

## File overview
- `app/ingestion`: loader, chunker, embedder, indexer
- `app/services`: retrieval, rag, governance, logging
- `app/db`: SQLAlchemy models/session and DB initialization
- `app/api/query.py`: FastAPI endpoint
- `evaluate.py`: evaluation script
