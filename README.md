# Architect AI Assistant (RAG Chatbot)

A Retrieval-Augmented Generation (RAG) chatbot built for **Architecture, Civil, and Construction professionals**.
It answers technical queries using uploaded documents like building codes, manuals, and project reports — ensuring responses are grounded in real data (no hallucinations).

---

## 🔧 Tech Stack

* **Python 3.11**
* **LangChain** – RAG orchestration
* **FAISS** – Vector database
* **Sentence Transformers** – Embeddings
* **Ollama (Mistral)** – Local LLM (offline)
* **Streamlit** – Web Interface

---

## 📂 Project Structure

```
architect_rag/
├── app.py
├── rag_pipeline.py
├── embedding_store.py
├── document_loader.py
├── prompt_template.py
├── data/            # Optional PDF uploads
├── assets/          # Output Screenshots 
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

### 2️⃣ Install Dependencies

```
pip install streamlit langchain langchain-community langchain-core
pip install langchain-huggingface langchain-text-splitters
pip install sentence-transformers faiss-cpu transformers accelerate pypdf
```

### 3️⃣ Install Ollama & Pull Model

```
ollama pull mistral
```

---

## ▶️ Run the Application

```
streamlit run app.py --server.fileWatcherType none
```

Open:

```
http://localhost:8501
```

---

## 💬 Example Questions

* What is the standard ceiling height for residential buildings?
* Explain fire safety requirements.
* Suggest sustainable materials for hot climates.
* Summarize the uploaded building code.

---

## 🧠 How It Works

1. Documents are split into semantic chunks.
2. Converted into embeddings.
3. Stored in FAISS for similarity search.
4. Query retrieves relevant context.
5. Local LLM generates grounded answer with references.
