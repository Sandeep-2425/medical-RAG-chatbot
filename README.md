# 🩺 Medical RAG Chatbot

An AI-powered **medical question-answering chatbot** built using **Retrieval-Augmented Generation (RAG)**. The system retrieves relevant information from a medical knowledge source using **FAISS vector search** and provides that context to an LLM to generate more grounded responses.

> ⚠️ **Medical Disclaimer**
>
> This project is developed for **educational and academic purposes only**. It is not intended to provide medical diagnosis, treatment, or professional medical advice. Always consult a qualified healthcare professional for medical concerns.

---

## 📌 Overview

Large Language Models can generate useful answers, but they may produce responses that are incomplete or not grounded in a specific knowledge source.

This project addresses that challenge using a **Retrieval-Augmented Generation pipeline**.

Instead of relying entirely on the LLM's internal knowledge, the chatbot:

1. Processes a medical reference document.
2. Splits the document into smaller chunks.
3. Converts the chunks into vector embeddings.
4. Stores the embeddings in a **FAISS vector database**.
5. Retrieves the most relevant information for a user's question.
6. Passes the retrieved context to an LLM.
7. Generates a context-aware response.

---

## 🔄 RAG Architecture

                 Medical Reference
                        │
                        ▼
              Document Processing
                        │
                        ▼
                  Text Chunking
                        │
                        ▼
                 Embedding Model
                        │
                        ▼
                 FAISS Vector Store
                        │
                        │
User Question ──────────┤
                        ▼
                Similarity Search
                        │
                        ▼
               Relevant Context
                        │
                        ▼
                      LLM
                        │
                        ▼
              Medical Chatbot Answer

---

## ✨ Key Features

-🤖 AI-powered medical question answering
-📚 Retrieval-Augmented Generation (RAG)
-🔎 Semantic similarity search
-🧠 FAISS-based vector retrieval
-📄 PDF-based knowledge source
-💬 Context-aware response generation
-🔐 Environment-variable based API configuration
-🧩 Modular RAG pipeline

---

## 🛠️ Tech Stack

| Technology                | Purpose                                     |
| ------------------------- | ------------------------------------------- |
| **Python**                | Core programming language                   |
| **LLM**                   | Natural-language response generation        |
| **RAG**                   | Combines retrieval with LLM generation      |
| **FAISS**                 | Vector similarity search                    |
| **Embeddings**            | Converts text into vector representations   |
| **PDF Processing**        | Extracts content from the medical reference |
| **Environment Variables** | Secure API configuration                    |

---

## 📂 Project Structure

Medical-RAG-Chatbot/
│
├── data/
│   └── README.md
│
├── src/
│   ├── create_memory_for_llm.py
│   ├── medibot.py
│   └── rag_pipeline.py
│
├── vectorstore/
│   └── db_faiss/
│       ├── index.faiss
│       └── index.pkl
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt

---

## 📁 Directory & File Description

| Path                           | Description                                                                                     |
| ------------------------------ | ----------------------------------------------------------------------------------------------- |
| `data/`                        | Location for the medical reference document used by the RAG pipeline                            |
| `src/create_memory_for_llm.py` | Creates/prepares the knowledge representation used by the chatbot                               |
| `src/rag_pipeline.py`          | Handles the retrieval-augmented generation workflow                                             |
| `src/medibot.py`               | Main chatbot/application entry point                                                            |
| `vectorstore/db_faiss/`        | Contains the generated FAISS index and metadata                                                 |
| `.env.example`                 | Template showing the required environment variables                                             |
| `.gitignore`                   | Prevents secrets, virtual environments, cache files, and unnecessary files from being committed |
| `requirements.txt`             | Python dependencies required by the project                                                     |
| `README.md`                    | Project documentation                                                                           |

---

## ⚙️ How It Works

### 1. 📄 Knowledge Source

A medical reference document is used as the primary knowledge source.

The original reference document is **not included in this repository** because of copyright/licensing considerations.

See data/README.md for more information.

### 2. ✂️ Document Processing

The source document is loaded and divided into smaller text chunks.

Chunking allows the retrieval system to work with focused pieces of information rather than searching through the entire document at once.

### 3. 🧠 Embedding Generation

Each text chunk is converted into a numerical vector representation using an embedding model.

These vectors capture the semantic meaning of the corresponding text.

### 4. 🔎 Vector Storage

The generated embeddings are stored in a **FAISS vector index**.

FAISS allows the system to efficiently search for vectors that are most similar to a user's question.

###  5. 💬 User Query

When a user submits a medical question, the question is converted into an embedding using the same embedding approach.

### 6. 📚 Context Retrieval

The vector store performs a similarity search and retrieves the most relevant chunks from the medical knowledge source.

### 7. 🤖 Response Generation

The retrieved context is supplied to the LLM along with the user's question.

The LLM then generates a response using the retrieved information as supporting context.

---

## 🚀 Getting Started

### Prerequisites

Make sure you have:

-Python 3.x installed
-Git installed
-Required API access/credentials for the configured LLM or embedding service

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR-USERNAME/Medical-RAG-Chatbot.git
cd Medical-RAG-Chatbot
```

### 2. Create a Virtual Environment
Windows
```bash
python -m venv venv
```
Activate it:
```bash
venv\Scripts\activate
```
macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a .env file in the project root.
Use .env.example as a template:
```bash
copy .env.example .env
```
Then open .env and add your actual API credentials.

Example:
```env
API_KEY=your_api_key_here
```
 #### 🔐 Never commit .env or expose API keys publicly.

### 5. Prepare the Knowledge Source
Obtain the required medical reference material through a legitimate source and place it inside:
```text
data/
```
The original reference document is not redistributed through this repository.

### 6. Run the Chatbot
From the project root:
```bash
python src/medibot.py
```
If the vector store needs to be generated again, run:
```bash
python src/create_memory_for_llm.py
```

---

## 💡 Example Questions

You can test the chatbot with questions such as:
```text
What are the common symptoms of diabetes?
What causes high blood pressure?
What are the symptoms of anemia?
What are common causes of headaches?
What are the risk factors for heart disease?
```
The chatbot retrieves relevant information from its configured medical knowledge source before generating the response.

---

## 🎯 Project Objectives

This project demonstrates the practical implementation of:

-Large Language Models
-Natural Language Processing
-Retrieval-Augmented Generation
-Semantic Search
-Vector Embeddings
-Vector Databases
-AI-powered Question Answering
-Knowledge-grounded response generation

The primary objective is to demonstrate how **external domain-specific knowledge can be combined with an LLM** to build a more context-aware question-answering system.

---

## 🔐 Security & Data Handling

Sensitive information should never be committed to the repository.

The project uses .gitignore to exclude:
```text
.env
venv/
.venv/
__pycache__/
*.pyc
```

Use .env.example to document required environment variables without exposing their actual values.

---

## ⚠️ Limitations

-The chatbot's responses depend on the quality and coverage of the underlying medical knowledge source.
-LLM-generated responses can still contain errors or hallucinations.
-The system should not be used for medical diagnosis or treatment decisions.
-Retrieval quality depends on the embedding model, chunking strategy, and search configuration.
-The current implementation is primarily designed as an academic/portfolio project.

---

## 🔮 Future Improvements

-🌐 Build a web-based interface
-🧠 Improve conversational memory
-📑 Display retrieved sources/cit.ations with responses
-🛡️ Add stronger medical safety gu.ardrails
-🔎 Implement hybrid search
-📊 Add retrieval and answer-quality evaluation metrics
-📚 Support multiple medical knowledge sources
-💬 Add persistent conversation history
-🧪 Add automated tests for the RAG pipeline
-🚀 Deploy the chatbot as a web application

---

## 👨‍💻 Author

**Sandeep Bisht**

MCA | Artificial Intelligence & Machine Learning

📧 **Email:** [ssandeepbisht2402@gmail.com](mailto:ssandeepbisht2402@gmail.com)

---

## 📜 Disclaimer

This project is intended **solely for educational and informational purposes**.

The chatbot is **not a medical professional** and must not be relied upon for diagnosis, treatment, emergency decisions, or other clinical decisions.

For medical concerns, always consult a qualified healthcare professional.