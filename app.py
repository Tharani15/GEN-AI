import streamlit as st
import os
from document_loader import load_documents, split_documents
from embedding_store import create_vector_store, load_vector_store
from rag_pipeline import build_conversational_chain

st.set_page_config(page_title="Architect AI Assistant", layout="wide")

st.title("🏗 Architect AI Assistant")
st.markdown("AI Assistant for Architecture, Civil & Construction Professionals")

# ======================
# Sidebar Upload
# ======================
st.sidebar.header("Upload Documents (Optional)")

uploaded_files = st.sidebar.file_uploader(
    "Upload Building Codes / Manuals (PDF)",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    with st.spinner("Processing documents..."):

        if not os.path.exists("data"):
            os.makedirs("data")

        for file in uploaded_files:
            with open(os.path.join("data", file.name), "wb") as f:
                f.write(file.getbuffer())

        docs = load_documents("data")
        chunks = split_documents(docs)
        vector_store = create_vector_store(chunks)

        st.session_state.vector_store = vector_store

    st.sidebar.success("Documents processed successfully!")

# ======================
# Load existing index (if any)
# ======================
if "vector_store" not in st.session_state:
    if os.path.exists("faiss_index"):
        st.session_state.vector_store = load_vector_store()

# ======================
# Build Chain
# ======================
if "vector_store" in st.session_state:
    chain = build_conversational_chain(st.session_state.vector_store)
    rag_mode = True
else:
    chain = build_conversational_chain(None)
    rag_mode = False

# ======================
# Chat UI
# ======================
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for role, msg in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(msg)

user_input = st.chat_input("Ask architectural compliance question...")

if user_input:

    st.session_state.chat_history.append(("user", user_input))

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            if rag_mode:
                # RAG Mode
                response = chain.invoke({"question": user_input})
                answer = response.get("answer", "")
                sources = response.get("source_documents", [])

            else:
                # Normal Chat Mode
                response = chain.invoke(user_input)

                # Extract clean text from AIMessage
                if hasattr(response, "content"):
                    answer = response.content
                else:
                    answer = str(response)

                sources = []

            st.markdown(answer)

            if sources:
                st.markdown("### 📚 Source References")
                for doc in sources:
                    st.write(
                        f"- {doc.metadata.get('source_file', 'Unknown')} | "
                        f"Page {doc.metadata.get('page', 'N/A')}"
                    )

    st.session_state.chat_history.append(("assistant", answer))
