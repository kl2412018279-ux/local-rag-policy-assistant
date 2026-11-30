import os
import chromadb
import ollama
from pypdf import PdfReader

DOCS_FOLDER = "docs"
EMBED_MODEL = "nomic-embed-text"


def read_file(path):
    """Read text from a .txt, .md or .pdf file."""
    if path.endswith(".pdf"):
        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def chunk_text(text, size=800, overlap=100):
    """Cut long text into small overlapping pieces."""
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks


client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("pkfz_docs")

for filename in os.listdir(DOCS_FOLDER):
    if not filename.endswith((".txt", ".md", ".pdf")):
        continue
    text = read_file(os.path.join(DOCS_FOLDER, filename))
    chunks = chunk_text(text)
    if not chunks:
        print(f"Skipped {filename} (no text found)")
        continue

    embeddings = ollama.embed(model=EMBED_MODEL, input=chunks)["embeddings"]
    collection.upsert(
        ids=[f"{filename}-{i}" for i in range(len(chunks))],
        documents=chunks,
        embeddings=embeddings,
        metadatas=[{"source": filename, "chunk": i} for i in range(len(chunks))],
    )
    print(f"Added {len(chunks)} chunks from {filename}")

print("Done! Total chunks in database:", collection.count())