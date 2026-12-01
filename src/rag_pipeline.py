import os
from pathlib import Path
from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate



from dotenv import load_dotenv
load_dotenv()


# Step 1: Setup LLM (ChatGroq)
Groq_api_key = os.environ.get("GROQ_API_KEY")


llm=ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.5,
    max_tokens=512,
    api_key=Groq_api_key
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_FAISS_PATH = str(PROJECT_ROOT / "vectorstore" / "db_faiss")

print("FAISS Database Path:", DB_FAISS_PATH)
print("Database Exists:", Path(DB_FAISS_PATH).exists())


embedding_model=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db=FAISS.load_local(DB_FAISS_PATH, embedding_model, allow_dangerous_deserialization=True)



retrieval_qa_chat_prompt = ChatPromptTemplate.from_template(
    """You are a medical assistant. Answer the question based only on the context.

Context:
{context}

Question:
{input}

Answer:"""
)
combine_docs_chain=create_stuff_documents_chain(llm,retrieval_qa_chat_prompt)
rag_chain=create_retrieval_chain(db.as_retriever(search_kwargs={'k':3}),combine_docs_chain)

def get_rag_response(query):
    return rag_chain.invoke({"input": query})
