import os
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
vector_store = None

def create_vector_store(text):
    global vector_store
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    
    docs = splitter.create_documents([text])
    vector_store = FAISS.from_documents(docs, embeddings)
    return "Vector store created"

def query_rag(question):
    global vector_store
    
    if not vector_store:
        return "No documents uploaded yet."
    
    llm = ChatOpenAI(
        temperature=0,
        openai_api_key=OPENAI_API_KEY
    )
    
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vector_store.as_retriever()
    )
    
    response = qa.run(question)
    return response
