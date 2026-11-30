# 🤖 Local RAG Policy Assistant

A Retrieval-Augmented Generation (RAG) API that answers questions about company policy documents — running **100% locally and free** using open-source LLMs.

![Chat UI](screenshots/chat-ui.png)

## ✨ Features
- Ask questions in **English or Bahasa Melayu**
- Answers grounded **only** in your documents (says "not found" instead of guessing)
- Returns the **source document** for every answer
- Supports `.txt`, `.md` and `.pdf` files
- REST API with interactive docs (Swagger UI)

## 🏗️ Architecture
```
Documents → Chunking → Embeddings (nomic-embed-text) → ChromaDB
                                                          ↓
Question → Embedding → Similarity search (top 3) → Llama 3.2 → Answer + Sources
```

## 🛠️ Tech Stack
Python · FastAPI · ChromaDB (vector database) · Ollama · Llama 3.2 · nomic-embed-text · pypdf · Streamlit

## 🚀 How to Run
1. Install [Python 3.12](https://www.python.org/) and [Ollama](https://ollama.com/)
2. Download the models:
   ```
   ollama pull llama3.2
   ollama pull nomic-embed-text
   ```
3. Set up the project:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Load documents into the vector database:
   ```
   python ingest.py
   ```
5. Start the API:
   ```
   uvicorn app:app --reload
   ```
6. Open http://127.0.0.1:8000/docs and try `POST /ask`
7. (Optional) Start the chat UI in a second terminal: streamlit run chat_ui.py , then open http://localhost:8501

## 💬 Example
**Request**
```json
{"question": "How many days before expiry must tenants renew their lease?"}
```
**Response**
```json
{"answer": "At least 90 days before expiry.", "sources": ["company_policy.txt"]}
```

## 📌 Notes
- Sample documents are fictional demo data.
- Inspired by real document-heavy workflows in port and free-zone operations.

## 🗺️ Roadmap
- [ ] Chat UI (Streamlit)
- [ ] LangChain / LangGraph version
- [ ] Answer quality evaluation
- [ ] Docker deployment
- [ ] - [x] Chat UI (Streamlit)
