# 🤖 Smart RAG Assistant

### AI-Powered Retrieval-Augmented Generation (RAG) System using LangChain, ChromaDB, Mistral AI & Streamlit

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)]()
[![LangChain](https://img.shields.io/badge/LangChain-RAG-green.svg)]()
[![ChromaDB](https://img.shields.io/badge/VectorDB-Chroma-orange.svg)]()
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-red.svg)]()

## 🚀 Live Demo

🔗 **Streamlit App:**https://rag-assistant-hamj99xcu647phs5ewjp4b.streamlit.app/

---

# 📌 Problem Statement

In today's digital world, users often have access to large amounts of unstructured information such as PDFs, reports, notes, technical documentation, and knowledge bases.

Finding relevant information manually can be:

* ⏳ Time-consuming
* 😵 Overwhelming
* ❌ Error-prone
* 📚 Difficult when documents are large

Traditional search systems rely on keyword matching and often fail to understand the actual meaning of a user's query.

### Real-Life Challenges

* Students searching through large study materials.
* Employees querying internal company documents.
* Researchers exploring lengthy reports.
* Businesses managing large knowledge repositories.
* Users spending significant time locating specific information.

---

# 💡 Solution

Smart RAG Assistant solves this problem using:

### Retrieval-Augmented Generation (RAG)

Instead of generating answers from memory alone, the system:

1. Retrieves relevant document chunks from a Vector Database.
2. Provides retrieved context to the LLM.
3. Generates context-aware answers.
4. Reduces hallucinations.
5. Improves answer accuracy.

---

# 🏗️ System Architecture

User Query
↓
Embedding Model (Mistral Embeddings)
↓
Chroma Vector Database
↓
Retriever
↓
Relevant Context Retrieval
↓
Mistral LLM
↓
Final Answer Generation

---

# ✨ Features

### 🤖 Intelligent Question Answering

Ask natural language questions from your knowledge base.

### 📚 Context-Aware Responses

Answers are generated using retrieved document context.

### 🔍 Semantic Search

Understands meaning instead of relying on exact keyword matching.

### ⚡ Fast Retrieval

Powered by ChromaDB vector search.

### 💬 Interactive Chat Interface

Modern Streamlit-based conversational UI.

### 📄 Document Grounding

Responses are based on retrieved document chunks.

### 🎯 Reduced Hallucination

Model answers only from relevant context.

### 📊 Knowledge Base Search

Search across large collections of documents efficiently.

---

# 🛠️ Tech Stack

| Technology | Purpose                |
| ---------- | ---------------------- |
| Python     | Core Development       |
| LangChain  | RAG Pipeline           |
| ChromaDB   | Vector Database        |
| Mistral AI | Embeddings & LLM       |
| Streamlit  | User Interface         |
| dotenv     | Environment Management |

---

# 📂 Project Structure

```bash
RAG-PROJECT/
│
├── chroma_db/
├── data/
├── retrievers/
│   ├── mainproject.py
│   └── UImainproject.py
│
├── .env
├── requirements.txt
└── README.md
```

---

# 🔄 Workflow

### Step 1

Documents are converted into embeddings.

### Step 2

Embeddings are stored in ChromaDB.

### Step 3

User submits a question.

### Step 4

Retriever finds relevant document chunks.

### Step 5

Retrieved context is passed to Mistral AI.

### Step 6

The model generates an accurate answer.

---

# 📸 Application Preview

Add screenshots here:

### Home Page

![Home](images/home.png)

### Question Answering

![QA](images/qa.png)

---

# 🎯 Example Questions

```text
What is Data Science?

Difference between AI and ML?

Explain Neural Networks.

What is Machine Learning?

What is Python used for?
```

---

# 💼 Real-World Applications

### 🎓 Education

Student learning assistants.

### 🏢 Enterprise Knowledge Base

Internal document search.

### 📚 Research Assistance

Research paper exploration.

### 🤖 AI Customer Support

Document-based support systems.

### 🏥 Healthcare Documentation

Medical knowledge retrieval.

### ⚖️ Legal Document Search

Context-aware legal document analysis.

---

# 📈 Future Enhancements

* PDF Upload Support
* Multi-PDF Retrieval
* Source Citations
* Conversation Memory
* Hybrid Search
* User Authentication
* Multi-LLM Support
* Response Analytics
* Cloud Deployment

---

# 🧠 Key Learnings

* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Embedding Models
* Semantic Search
* Prompt Engineering
* LangChain Pipelines
* LLM Integration
* Streamlit Deployment

---

# 👨‍💻 Author

Dimpal Kumari Singh

Civil Engineering Undergraduate
MNNIT Allahabad

---

# ⭐ If you found this project useful

Please consider giving it a star on GitHub!
⭐ Star the repository to support the project.
