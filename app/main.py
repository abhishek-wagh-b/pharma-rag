from fastapi import FastAPI
from app.api.query import router
from app.ingestion.loader import ingest
from app.db.session import init_db

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()
    ingest()

app.include_router(router)