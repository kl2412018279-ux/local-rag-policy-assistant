"""RAG core: LangChain components + LangGraph workflow."""
import os
import re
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

# ---------- Prompts ----------
SYSTEM_PROMPT = """You are a helpful policy assistant.
Rules:
1. Answer ONLY using facts that are explicitly stated in the context. Never guess, assume or infer missing details.
2. If the context does not explicitly contain the answer, reply exactly: "{not_found}"
3. Keep answers short and clear (1-3 sentences).
4. {language_rule}"""

NOT_FOUND = {
    "en": "I couldn't find that in the documents.",
    "ms": "Maaf, saya tidak jumpa maklumat itu dalam dokumen.",
}
LANGUAGE_RULE = {
    "en": "Reply in English only. Do not use any Malay words.",
    "ms": "Jawab dalam Bahasa Melayu (Malaysia) sahaja. Jangan guna Bahasa Indonesia.",
}

REWRITE_PROMPT = (
    "Translate the user's question from Malay to English. "
    "Reply with the English question only, nothing else."
)

TRANSLATE_PROMPT = """Translate the text into Bahasa Melayu (Malaysia). Do NOT use Bahasa Indonesia words.
Keep all numbers, amounts (RM), times, dates and names exactly the same.
Use these terms: Head of Department = Ketua Jabatan; approved = diluluskan; quotation = sebut harga;
working days = hari bekerja; annual leave = cuti tahunan; maternity leave = cuti bersalin;
password = kata laluan; visitor = pelawat; guard house = pondok pengawal.
Reply with the translation only, nothing else."""

MALAY_HINTS = {
    "apa", "berapa", "bagaimana", "siapa", "bila", "mana", "yang", "untuk", "perlu",
    "boleh", "adakah", "hari", "cuti", "staf", "pelawat", "penyewa", "kata", "laluan",
    "pembelian", "permohonan", "dan", "dengan", "tahunan", "kerap", "lama", "saya",
}


def question_language(question: str) -> str:
    """Simple rule: 2+ common Malay words = Malay, otherwise English."""
    words = re.findall(r"[a-zA-Z]+", question.lower())
    return "ms" if sum(w in MALAY_HINTS for w in words) >= 2 else "en"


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


def list_sources() -> List[str]:
    """Names of all documents in the vector store."""
    data = vectorstore._collection.get(include=["metadatas"])
    return sorted({m.get("source", "unknown") for m in data["metadatas"]})


def delete_source(name: str) -> None:
    """Remove all chunks of one document."""
    vectorstore.delete(where={"source": name})


# ---------- LangGraph workflow ----------
# START -> rewrite -> retrieve -> (found?) -> generate -> translate -> END
#                                        \-> no_answer -> END
class RAGState(TypedDict):
    question: str
    search_query: str
    documents: List[Document]
    answer: str


def rewrite(state: RAGState):
    """Malay questions are translated to English for searching, because the
    documents and the embedding model are English. English passes through."""
    if question_language(state["question"]) == "en":
        return {"search_query": state["question"]}
    messages = [
        ("system", REWRITE_PROMPT),
        ("human", state["question"]),
    ]
    translated = llm.invoke(messages).content.strip()
    return {"search_query": translated or state["question"]}


def retrieve(state: RAGState):
    docs = vectorstore.similarity_search(state["search_query"], k=4)
    return {"documents": docs}


def route(state: RAGState):
    return "generate" if state["documents"] else "no_answer"


def generate(state: RAGState):
    """Always reason and answer in English: small models are strongest in English."""
    system = SYSTEM_PROMPT.format(not_found=NOT_FOUND["en"], language_rule=LANGUAGE_RULE["en"])
    context = "\n\n---\n\n".join(d.page_content for d in state["documents"])
    messages = [
        ("system", system),
        ("human", f"Context:\n{context}\n\nQuestion: {state['search_query']}"),
    ]
    response = llm.invoke(messages)
    return {"answer": response.content.strip()}


def translate(state: RAGState):
    """Malay questions get the English answer translated into Malaysian Malay."""
    if question_language(state["question"]) == "en":
        return {"answer": state["answer"]}
    if "couldn't find" in state["answer"].lower():
        return {"answer": NOT_FOUND["ms"]}
    messages = [
        ("system", TRANSLATE_PROMPT),
        ("human", state["answer"]),
    ]
    response = llm.invoke(messages)
    return {"answer": response.content.strip()}


def no_answer(state: RAGState):
    return {"answer": NOT_FOUND[question_language(state["question"])]}


graph = StateGraph(RAGState)
graph.add_node("rewrite", rewrite)
graph.add_node("retrieve", retrieve)
graph.add_node("generate", generate)
graph.add_node("translate", translate)
graph.add_node("no_answer", no_answer)
graph.add_edge(START, "rewrite")
graph.add_edge("rewrite", "retrieve")
graph.add_conditional_edges("retrieve", route, {"generate": "generate", "no_answer": "no_answer"})
graph.add_edge("generate", "translate")
graph.add_edge("translate", END)
graph.add_edge("no_answer", END)
rag_graph = graph.compile()


def ask(question: str) -> dict:
    """Run the LangGraph workflow and return answer + sources."""
    result = rag_graph.invoke({"question": question, "search_query": "", "documents": [], "answer": ""})
    sources = sorted({d.metadata.get("source", "unknown") for d in result["documents"]})
    return {"answer": result["answer"], "sources": sources, "search_query": result["search_query"]}