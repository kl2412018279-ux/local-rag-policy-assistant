# 🤖 Local RAG Policy Assistant

A Retrieval-Augmented Generation (RAG) assistant that answers questions about company policy documents in **English and Bahasa Melayu** — built with **LangChain + LangGraph**, running **100% locally and free** on open-source LLMs, packaged with **Docker**.

![Chat UI](screenshots/chat-ui.png)

## ✨ Features
- 💬 Ask questions in **English or Bahasa Melayu** — answers come back in the same language
- 📄 **Upload PDF, TXT or MD files** from the chat screen, see loaded documents, remove them
- 🎯 Answers grounded **only** in your documents — says "not found" instead of guessing
- 🔗 Returns the **source documents** for every answer
- 🧭 **LangGraph workflow** with query translation, conditional routing and answer translation
- 📊 **Evaluation pipeline** measuring retrieval, correctness, language match, refusals and latency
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
START → rewrite (BM→EN query) → retrieve → documents found? ── yes → generate (EN) → translate (EN→BM if needed) → END
                                                            └─ no  → no_answer → END
```

## 📊 Evaluation Results
Tested on **29 questions**: 24 answerable (16 English, 8 Bahasa Melayu, across 6 documents, incl. a two-fact question) and 5 out-of-scope trick questions (incl. a near-miss: parking is in the docs, a parking *fee* is not).

| Metric | Baseline | v2 | v3 | **v4 (final)** |
|---|---|---|---|---|
| Retrieval hit rate | 92% | 92% | 100% | **100%** |
| Answer correctness | 83% | 79% | 79% | **96%** |
| Language match | 92% | 100% | 100% | **100%** |
| Overall pass (in-scope) | 79% | 79% | 79% | **96%** |
| Refusal accuracy | 80% | 100% | 100% | **100%** |
| Avg latency | 14.5s | 7.4s | 13.4s | **11.0s** |

**What changed each round**
- **v2 — language-aware prompts:** detect the question language and instruct the model explicitly; stricter "explicit facts only" rule → fixed mixed-language replies and hallucinations.
- **v3 — query translation:** Malay questions are translated to English before vector search (documents and embedding model are English) → retrieval 92% → 100%.
- **v4 — answer in English, then translate:** the small model reasons in English and a separate step translates the answer into Malaysian Malay with a glossary → Malay answers fixed, overall 79% → 96%.

**Trade-off:** Malay questions use 3 LLM calls (translate → answer → translate), so they are slower than English ones.

Reports: [`baseline`](eval/results_baseline.md) · [`v2`](eval/results_v2.md) · [`v3`](eval/results_v3.md) · [`v4`](eval/results_v4.md)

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
├── eval/                    # Test questions + results reports (baseline → v4)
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
- [x] Evaluation pipeline (harder set + language check)
- [x] Bilingual EN/BM pipeline (query + answer translation)
- [x] Docker Compose deployment
- [ ] Multi-turn chat memory
- [ ] Multi-agent routing (HR / IT / Leasing / Facilities)

## 📌 Notes
- All sample documents are **fictional demo data**.
- Inspired by document-heavy workflows in port and free-zone operations.
