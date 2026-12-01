import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from rag_core import ask as rag_ask, count, add_file, list_sources, delete_source, SUPPORTED

UPLOAD_FOLDER = "uploads"
MAX_MB = 20
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = FastAPI(title="Policy Assistant RAG API (LangChain + LangGraph)")


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {"status": "running", "chunks_in_database": count()}


@app.post("/ask")
def ask(q: Question):
    if count() == 0:
        return {"answer": "No documents loaded. Upload a document or run: python ingest.py", "sources": []}
    return rag_ask(q.question)


@app.post("/upload")
def upload(file: UploadFile = File(...)):
    filename = os.path.basename(file.filename or "")
    if not filename.lower().endswith(SUPPORTED):
        raise HTTPException(status_code=400, detail="Only .pdf, .txt and .md files are supported.")

    content = file.file.read()
    if len(content) > MAX_MB * 1024 * 1024:
        raise HTTPException(status_code=400, detail=f"File too large (max {MAX_MB} MB).")

    path = os.path.join(UPLOAD_FOLDER, filename)
    with open(path, "wb") as f:
        f.write(content)

    chunks = add_file(path)
    if chunks == 0:
        raise HTTPException(status_code=400, detail="No readable text found. Scanned PDFs (images) are not supported yet.")
    return {"filename": filename, "chunks_added": chunks, "total_chunks": count()}


@app.get("/documents")
def documents():
    return {"documents": list_sources(), "total_chunks": count()}


@app.delete("/documents/{name}")
def remove_document(name: str):
    delete_source(name)
    path = os.path.join(UPLOAD_FOLDER, os.path.basename(name))
    if os.path.exists(path):
        os.remove(path)
    return {"deleted": name, "total_chunks": count()}