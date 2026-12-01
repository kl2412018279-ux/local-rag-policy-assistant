"""RAG core: LangChain components + LangGraph workflow."""
import os
from typing import List, TypedDict

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma
from langgraph.graph import StateGraph, START, END

# ---------- Settings ----------
DOCS_FOLDER = "docs"
DB_FOLDER = "vectorstore"
EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "llama3.2"
SUPPORTED = (".txt", ".md", ".pdf")
OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

SYSTEM_PROMPT = """You are a helpful policy assistant.
Answer ONLY using the context provided.
If the answer is not in the context, say: "I couldn't find that in the documents."
Keep answers short and clear. Reply in the same language as the question (English or Bahasa Melayu)."""

# ---------- LangChain components ----------
embeddings = OllamaEmbeddings(model=EMBED_MODEL, base_url=OLLAMA_URL)
llm = ChatOllama(model=CHAT_MODEL, temperature=0, base_url=OLLAMA_URL)
vectorstore = Chroma(
    collection_name="policy_docs",
    embedding_function=embeddings,
    persist_directory=DB_FOLDER,
)
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)


def count() -> int:
    """How many chunks are stored."""
    return vectorstore._collection.count()


def load_file(path: str) -> List[Document]:
    """Read a .txt/.md/.pdf file into LangChain Documents."""
    name = os.path.basename(path)
    if path.lower().endswith(".pdf"):
        reader = PdfReader(path)
        return [
            Document(page_content=page.extract_text() or "", metadata={"source": name, "page": i + 1})
            for i, page in enumerate(reader.pages)
        ]
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return [Document(page_content=f.read(), metadata={"source": name})]


def add_file(path: str) -> int:
    """Split a file into chunks and store them. Re-adding a file replaces its old chunks."""
    name = os.path.basename(path)
    docs = [d for d in load_file(path) if d.page_content.strip()]
    chunks = splitter.split_documents(docs)
    if not chunks:
        return 0
    try:
        vectorstore.delete(where={"source": name})  # remove old version of this file
    except Exception:
        pass
    ids = [f"{name}-{i}" for i in range(len(chunks))]
    vectorstore.add_documents(chunks, ids=ids)
    return len(chunks)


# ---------- LangGraph workflow ----------

def list_sources() -> List[str]:
    """Names of all documents in the vector store."""
    data = vectorstore._collection.get(include=["metadatas"])
    return sorted({m.get("source", "unknown") for m in data["metadatas"]})


def delete_source(name: str) -> None:
    """Remove all chunks of one document."""
    vectorstore.delete(where={"source": name})
    # add under the langchain workflow
class RAGState(TypedDict):
    question: str
    documents: List[Document]
    answer: str


def retrieve(state: RAGState):
    docs = vectorstore.similarity_search(state["question"], k=3)
    return {"documents": docs}


def route(state: RAGState):
    return "generate" if state["documents"] else "no_answer"


def generate(state: RAGState):
    context = "\n\n---\n\n".join(d.page_content for d in state["documents"])
    messages = [
        ("system", SYSTEM_PROMPT),
        ("human", f"Context:\n{context}\n\nQuestion: {state['question']}"),
    ]
    response = llm.invoke(messages)
    return {"answer": response.content}


def no_answer(state: RAGState):
    return {"answer": "I couldn't find that in the documents."}


graph = StateGraph(RAGState)
graph.add_node("retrieve", retrieve)
graph.add_node("generate", generate)
graph.add_node("no_answer", no_answer)
graph.add_edge(START, "retrieve")
graph.add_conditional_edges("retrieve", route, {"generate": "generate", "no_answer": "no_answer"})
graph.add_edge("generate", END)
graph.add_edge("no_answer", END)
rag_graph = graph.compile()


def ask(question: str) -> dict:
    """Run the LangGraph workflow and return answer + sources."""
    result = rag_graph.invoke({"question": question, "documents": [], "answer": ""})
    sources = sorted({d.metadata.get("source", "unknown") for d in result["documents"]})
    return {"answer": result["answer"], "sources": sources}