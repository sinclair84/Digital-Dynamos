from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from rag import create_vector_store, query_rag
import pandas as pd
from pypdf import PdfReader
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload-doc/")
async def upload_doc(file: UploadFile = File(...)):
    content = await file.read()
    
    if file.filename.endswith(".pdf"):
        pdf = PdfReader(io.BytesIO(content))
        text = ""
        for page in pdf.pages:
            text += page.extract_text()
    else:
        text = content.decode()
    
    create_vector_store(text)
    return {"message": "Document processed successfully"}

@app.post("/ask/")
async def ask_question(question: str):
    answer = query_rag(question)
    return {"answer": answer}

@app.post("/sales-insights/")
async def sales_insights(file: UploadFile = File(...)):
    content = await file.read()
    df = pd.read_csv(io.BytesIO(content))
    
    summary = df.describe().to_string()
    
    insights = f"""
Sales Data Summary:
{summary}

Key Recommendations:
- Focus on high-performing regions.
- Improve low conversion segments.
- Optimize campaign budget allocation.
"""
    
    return {"insights": insights}
