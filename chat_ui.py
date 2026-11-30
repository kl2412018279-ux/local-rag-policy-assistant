import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="Policy Assistant", page_icon="🤖")
st.title("🤖 Policy Assistant")
st.caption("Ask about leave, IT requests, lease renewal or maintenance. Runs 100% locally.")

# Sidebar
with st.sidebar:
    st.header("About")
    st.write("A local RAG assistant built with FastAPI, ChromaDB, Ollama (Llama 3.2) and Streamlit.")
    st.subheader("Try asking")
    st.write("- How many days before expiry must tenants renew their lease?")
    st.write("- Berapa hari cuti tahunan untuk staf 3 tahun?")
    st.write("- How fast are urgent facility issues handled?")
    if st.button("🗑️ Clear chat"):
        st.session_state.messages = []
        st.rerun()

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# New question
question = st.chat_input("Type your question...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                r = requests.post(API_URL, json={"question": question}, timeout=180)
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