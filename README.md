🩺 Medical Chatbot

An AI-powered medical chatbot designed to answer health-related questions using a Retrieval-Augmented Generation (RAG) approach. The system uses a medical knowledge source, converts relevant information into vector embeddings, retrieves contextually relevant content, and uses it to generate more grounded responses.

⚠️ Medical Disclaimer: This project is intended for educational and informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. Users should consult a qualified healthcare professional for medical concerns.

📌 Overview

The Medical Chatbot is an academic AI/ML project that explores how Large Language Models (LLMs) can be combined with document retrieval to build a more context-aware question-answering system for medical information.

Instead of relying only on the model's general knowledge, the chatbot retrieves relevant information from a medical reference document and uses that context when generating an answer.

🔄 RAG Workflow

Medical Reference PDF
        ↓
Document Processing
        ↓
Text Chunking
        ↓
Embeddings
        ↓
FAISS Vector Store
        ↓
Relevant Context Retrieval
        ↓
LLM
        ↓
Medical Chatbot Response

✨ Key Features

🤖 AI-powered medical question answering

📚 Retrieval-Augmented Generation (RAG)

🔎 Semantic search over medical reference material

🧠 Vector-based document retrieval using FAISS

💬 Context-aware responses

📄 PDF-based medical knowledge source

🔐 Environment-variable support for API credentials

🧩 Modular RAG pipeline

🛠️ Technologies Used

Python

Large Language Models (LLMs)

Retrieval-Augmented Generation (RAG)

FAISS

Vector Embeddings

PDF Document Processing

Environment Variables / .env

The exact libraries and model/provider can be found in requirements.txt.

📂 Project Structure

Medical-Chatbot/
│
├── data/
│   └── The_GALE_ENCYCLOPEDIA_OF_M...
│
├── vectorstore_db_faiss/
│   ├── index.faiss
│   └── index.pkl
│
├── create_memory_for_llm.py
├── medibot.py
├── rag_pipeline.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

File Description

File / Folder

Purpose

data/

Contains the medical reference document(s) used as the knowledge source

vectorstore_db_faiss/

Stores the generated FAISS vector index and metadata

create_memory_for_llm.py

Handles preparation/creation of the knowledge used by the chatbot

rag_pipeline.py

Contains the retrieval and RAG pipeline logic

medibot.py

Main chatbot/application script

.env

Stores environment variables and API credentials locally

.gitignore

Prevents sensitive or unnecessary files from being committed

requirements.txt

Lists Python dependencies

README.md

Project documentation

⚙️ How It Works

1. Knowledge Source

A medical reference document is provided as the chatbot's knowledge base.

2. Document Processing

The document is loaded and divided into smaller text chunks so that relevant sections can be retrieved efficiently.

3. Embedding Generation

The text chunks are converted into numerical vector representations using an embedding model.

4. Vector Storage

The embeddings are stored in a FAISS vector index, allowing efficient similarity-based retrieval.

5. User Query

When a user asks a medical question, the query is converted into an embedding and compared with the stored vectors.

6. Context Retrieval

The most relevant medical information is retrieved from the vector database.

7. Response Generation

The retrieved context is passed to the language model to generate a relevant and context-aware response.

🚀 Installation & Setup

1. Clone the Repository

git clone https://github.com/YOUR-USERNAME/Medical-Chatbot.git
cd Medical-Chatbot

2. Create a Virtual Environment

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

3. Install Dependencies

pip install -r requirements.txt

4. Configure Environment Variables

Create a .env file in the project root and add the required API credentials/environment variables.

Example:

API_KEY=your_api_key_here

Do not commit .env to GitHub.

5. Run the Project

python medibot.py

💡 Example Questions

The chatbot can be tested with questions such as:

What are the common symptoms of diabetes?

What causes high blood pressure?

What are the symptoms of anemia?

What are common causes of headaches?

What are the risk factors for heart disease?

The chatbot should provide answers based on the information available in its configured medical knowledge source.

🎯 Objective

The primary objective of this project is to demonstrate the practical application of:

Large Language Models

Natural Language Processing

Semantic Search

Vector Databases

Retrieval-Augmented Generation

AI-powered Question Answering

The project also demonstrates how external knowledge can be integrated with an LLM to produce more grounded responses.

🔮 Future Improvements

Add a web-based user interface

Improve conversation memory

Add source/citation display for retrieved information

Add stronger medical safety guardrails

Improve retrieval accuracy with hybrid search

Add evaluation metrics for chatbot responses

Support multiple medical documents

Add conversation history

Deploy the chatbot as a web application

Add automated testing for the RAG pipeline

👨‍💻 Author

Sandeep Bisht

MCA | Artificial Intelligence & Machine Learning

📧 Email: ssandeepbisht@gmail.com