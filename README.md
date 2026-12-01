# 🤖 Local RAG Policy Assistant

A Retrieval-Augmented Generation (RAG) assistant that answers questions about company policy documents — built with **LangChain + LangGraph**, running **100% locally and free** on open-source LLMs, packaged with **Docker**.

![Chat UI](screenshots/chat-ui.png)

## ✨ Features
- 💬 Ask questions in **English or Bahasa Melayu**
- 📄 **Upload PDF, TXT or MD files** from the chat screen, see loaded documents, remove them
- 🎯 Answers grounded **only** in your documents — says "not found" instead of guessing
- 🔗 Returns the **source documents** for every answer
- 🧭 **LangGraph workflow** with conditional routing (retrieve → generate / no-answer)
- 📊 **Evaluation pipeline** measuring retrieval, accuracy, refusals and latency
- 🐳 **One-command start** with Docker Compose

## 🏗️ Architecture
```
Streamlit chat UI  ──►  FastAPI  ──►  LangGraph workflow  ──►  Ollama (Llama 3.2)
   (upload, chat)      (/ask, /upload,     │
                        /documents)        ▼
                                     ChromaDB vector store
                                  (nomic-embed-text embeddings)
```

**LangGraph workflow**
```
START → retrieve → documents found? ── yes → generate → END
                                    └─ no  → no_answer → END
```

## 📊 Evaluation Results
Tested on 15 questions (12 answerable in EN/BM across 2 documents, 3 out-of-scope trick questions).

| Metric | Score |
|---|---|
| Retrieval hit rate | 100% |
| Answer accuracy | 100% |
| Refusal accuracy (out-of-scope) | 100% |
| Average latency | 3.8s |

Full report: [`eval/results.md`](eval/results.md)

**Known limitations (next improvements):** the test set is small, so retrieval is not yet stress-tested; the model occasionally replies in mixed English/Malay; there is no multi-turn chat memory yet.

## 🛠️ Tech Stack
Python · LangChain · LangGraph · ChromaDB · Ollama · Llama 3.2 · nomic-embed-text · FastAPI · Streamlit · pypdf · Docker Compose

## 🚀 Quick Start (Docker)

**Option A — everything in Docker** (downloads the models, ~2.3 GB first time):
```
docker compose up --build
```

**Option B — use Ollama already installed on your computer** (no model download):
```
ollama pull llama3.2
ollama pull nomic-embed-text
docker compose -f docker-compose.local.yml up --build
```

Then open **http://localhost:8501** 🎉

> Option B exists because some corporate networks inspect HTTPS traffic, which blocks model downloads inside containers.

## 💻 Run Without Docker
1. Install [Python 3.12](https://www.python.org/) and [Ollama](https://ollama.com/), then:
   ```
   ollama pull llama3.2
   ollama pull nomic-embed-text
   ```
2. Set up and load documents:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python ingest.py
   ```
3. Start the API (terminal 1) and the chat UI (terminal 2):
   ```
   uvicorn app:app --reload
   streamlit run chat_ui.py
   ```
4. Run the evaluation:
   ```
   python run_eval.py
   ```

## 🔌 API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check + chunk count |
| POST | `/ask` | Ask a question → answer + sources |
| POST | `/upload` | Upload a PDF/TXT/MD file |
| GET | `/documents` | List loaded documents |
| DELETE | `/documents/{name}` | Remove a document |

Interactive docs: **http://localhost:8000/docs**

## 📁 Project Structure
```
├── rag_core.py              # LangChain components + LangGraph workflow
├── app.py                   # FastAPI backend
├── chat_ui.py               # Streamlit chat UI
├── ingest.py                # Loads docs/ into the vector store
├── run_eval.py              # Evaluation script
├── eval/                    # Test questions + results report
├── docs/                    # Sample (fictional) policy documents
├── Dockerfile
├── docker-compose.yml       # Full stack incl. Ollama
└── docker-compose.local.yml # Uses host Ollama
```

## 🗺️ Roadmap
- [x] RAG API with FastAPI + ChromaDB
- [x] Streamlit chat UI
- [x] LangChain / LangGraph engine
- [x] Document upload and management
- [x] Evaluation pipeline
- [x] Docker Compose deployment
- [ ] Multi-turn chat memory
- [ ] Harder evaluation set + language-consistency check
- [ ] Multi-agent routing (HR / IT / Leasing / Facilities)

## 📌 Notes
- All sample documents are **fictional demo data**.
- Inspired by document-heavy workflows in port and free-zone operations.
