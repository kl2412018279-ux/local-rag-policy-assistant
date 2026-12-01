from fastapi import FastAPI
from pydantic import BaseModel
from rag_core import ask as rag_ask, count

app = FastAPI(title="Policy Assistant RAG API (LangChain + LangGraph)")


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {"status": "running", "chunks_in_database": count()}


@app.post("/ask")
def ask(q: Question):
    if count() == 0:
        return {"answer": "No documents loaded. Run: python ingest.py", "sources": []}
    return rag_ask(q.question)