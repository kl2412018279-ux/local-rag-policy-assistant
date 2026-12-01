import os
import requests
import streamlit as st

API = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="Policy Assistant", page_icon="🤖")
st.title("🤖 Policy Assistant")
st.caption("Upload your documents, then ask questions. Runs 100% locally.")

# ---------- Sidebar: knowledge base ----------
with st.sidebar:
    st.header("📂 Knowledge base")

    uploaded = st.file_uploader(
        "Upload documents (PDF, TXT, MD)",
        type=["pdf", "txt", "md"],
        accept_multiple_files=True,
    )
    if uploaded and st.button("➕ Add to knowledge base"):
        for f in uploaded:
            with st.spinner(f"Processing {f.name}..."):
                try:
                    r = requests.post(
                        f"{API}/upload",
                        files={"file": (f.name, f.getvalue(), f.type or "application/octet-stream")},
                        timeout=600,
                    )
                    if r.ok:
                        st.success(f"✅ {f.name}: {r.json()['chunks_added']} chunks added")
                    else:
                        try:
                            detail = r.json().get("detail", r.text)
                        except Exception:
                            detail = r.text
                        st.error(f"❌ {f.name}: {detail}")
                except requests.exceptions.ConnectionError:
                    st.error("⚠️ Can't reach the API. Is uvicorn running?")

    # Document list
    try:
        docs = requests.get(f"{API}/documents", timeout=10).json()["documents"]
    except Exception:
        docs = []

    st.subheader(f"Documents ({len(docs)})")
    for d in docs:
        st.write(f"📄 {d}")

    if docs:
        to_delete = st.selectbox("Remove a document", docs)
        if st.button("🗑️ Remove"):
            requests.delete(f"{API}/documents/{requests.utils.quote(to_delete)}", timeout=30)
            st.rerun()

    st.divider()
    if st.button("🧹 Clear chat"):
        st.session_state.messages = []
        st.rerun()

# ---------- Chat ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask about your documents...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                r = requests.post(f"{API}/ask", json={"question": question}, timeout=180)
                r.raise_for_status()
                data = r.json()
                answer = data["answer"]
                if data.get("sources"):
                    answer += "\n\n📄 *Sources: " + ", ".join(data["sources"]) + "*"
            except requests.exceptions.ConnectionError:
                answer = "⚠️ Can't reach the API. Is `uvicorn app:app --reload` running?"
            except Exception as e:
                answer = f"⚠️ Error: {e}"
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})