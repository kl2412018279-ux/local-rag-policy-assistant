import chromadb
import ollama
from fastapi import FastAPI
from pydantic import BaseModel

EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "llama3.2"

SYSTEM_PROMPT = """You are a helpful policy assistant.
Answer ONLY using the context provided.
If the answer is not in the context, say: "I couldn't find that in the documents."
Keep answers short and clear. Reply in the same language as the question (English or Bahasa Melayu)."""

app = FastAPI(title="Policy Assistant RAG API")
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("pkfz_docs")


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {"status": "running", "chunks_in_database": collection.count()}


@app.post("/ask")
def ask(q: Question):
    if collection.count() == 0:
        return {"answer": "No documents loaded. Run: python ingest.py", "sources": []}

    # 1. Turn the question into numbers
    q_embedding = ollama.embed(model=EMBED_MODEL, input=q.question)["embeddings"][0]

    # 2. Find the 3 most relevant document pieces
    results = collection.query(
        query_embeddings=[q_embedding],
        n_results=min(3, collection.count()),
    )
    chunks = results["documents"][0]
    sources = sorted({m["source"] for m in results["metadatas"][0]})

    # 3. Ask the AI using those pieces as context
    context = "\n\n---\n\n".join(chunks)
    response = ollama.chat(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {q.question}"},
        ],
    )

    return {"answer": response["message"]["content"], "sources": sources}