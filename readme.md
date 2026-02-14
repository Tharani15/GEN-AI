# 📐 Architect AI Assistant — RAG-Based Architectural Knowledge System

A domain-specific Retrieval-Augmented Generation (RAG) chatbot designed for **Architecture, Civil, and Construction professionals**.

This assistant provides regulation-aware answers using uploaded documents such as building codes, project manuals, and material specifications.

---

## 🚀 Features

* Ask architecture & construction-related questions
* Retrieve answers grounded in uploaded PDFs
* Supports Building Codes, Design Manuals, Project Docs
* Shows source references for every answer
* Works fully **offline** using a local LLM (no OpenAI API required)
* Conversational memory for follow-up questions
* Semantic search using FAISS vector database

---

## 🧠 Technical Stack

| Component    | Technology                 |
| ------------ | -------------------------- |
| LLM          | Mistral (Local via Ollama) |
| Embeddings   | Sentence Transformers      |
| Vector Store | FAISS                      |
| Framework    | LangChain                  |
| Frontend     | Streamlit                  |
| Language     | Python 3.11                |

---

## ⚙️ Installation Guide

### 1️⃣ Install Python 3.11.9

Download python

✔ During installation, enable:
Add Python to PATH

Verify:
python --version

---

### 2️⃣ Install Visual Studio Code

Download:
https://code.visualstudio.com/

Install the **Python Extension** inside VS Code.

---

### 3️⃣ Clone the Repository

git clone <your-repo-url>
cd architect_rag

---

### 4️⃣ Create Virtual Environment

python -m venv venv

Activate it (Windows):
venv\Scripts\activate

You should see:
(venv)

---

### 5️⃣ Install Required Libraries

pip install streamlit
pip install langchain langchain-community langchain-core
pip install langchain-huggingface langchain-text-splitters
pip install sentence-transformers faiss-cpu
pip install transformers accelerate pypdf

---

### 6️⃣ Install Ollama (Local LLM Runtime)

Download:
https://ollama.com/download

Verify installation:
ollama --version

---

### 7️⃣ Pull the Mistral Model

ollama pull mistral

Test the model:
ollama run mistral

Exit test mode:
/bye

---

## 📂 Project Structure

architect_rag/
│
├── app.py                # Streamlit UI
├── rag_pipeline.py       # RAG orchestration
├── embedding_store.py    # FAISS vector DB
├── document_loader.py    # PDF processing
├── prompt_template.py    # Architect system prompt
├── data/                 # Uploaded documents stored here
└── README.md

---

## ▶️ Running the Application

Activate environment:
venv\Scripts\activate

Run Streamlit:
streamlit run app.py --server.fileWatcherType none

Open browser:
http://localhost:8501

---

## 🧪 Demo Usage

1️⃣ Ask a general architecture question
2️⃣ Upload a Building Code PDF (optional)
3️⃣ Click **Process Documents**
4️⃣ Ask regulation-specific questions
5️⃣ Observe answers grounded in document sources

---

## 💬 Example Questions

What is the recommended ceiling height for residential buildings?
Explain ventilation standards mentioned in the document.
Suggest sustainable materials for hot climates.
What fire safety provisions are required?
Summarize the uploaded project guidelines.

---

## ⚠️ Common Issues & Fixes

| Issue                | Solution                                      |
| -------------------- | --------------------------------------------- |
| Model not responding | Ensure Ollama is running                      |
| Port 11434 error     | Ollama already active (normal)                |
| First query slow     | Model warm-up time                            |
| Import errors        | Ensure virtual environment is active          |
| No answers retrieved | Upload document and click "Process Documents" |

---

## 🔍 How It Works (Architecture)

1. PDFs are loaded and split into semantic chunks
2. Chunks converted into embeddings using Sentence Transformers
3. Stored in FAISS vector database
4. User query → similarity search retrieves relevant context
5. Mistral LLM generates grounded response
6. Answer returned with document source reference

---

## 🌐 Offline Capability

This system runs entirely locally:

* No OpenAI API
* No internet required after setup
* Data remains private

---

## 📌 Use Case

Designed for:

* Architects
* Civil Engineers
* Construction Consultants
* Urban Planners
* Academic Research


