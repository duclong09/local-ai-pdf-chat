from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

import chromadb
import requests
import uuid
import os

# =========================
# FASTAPI
# =========================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# AI MODEL
# =========================

model = SentenceTransformer("all-MiniLM-L6-v2")

# =========================
# CHROMADB
# =========================

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="pdf_rag"
)

# =========================
# REQUEST MODEL
# =========================

class QuestionRequest(BaseModel):
    question: str

# =========================
# CHUNK FUNCTION
# =========================

def create_chunks(text, chunk_size=1000):

    chunks = []

    for i in range(0, len(text), chunk_size):

        chunk = text[i:i + chunk_size]

        if chunk.strip():
            chunks.append(chunk)

    return chunks

# =========================
# UPLOAD PDF
# =========================

@app.post("/upload")

async def upload_pdf(file: UploadFile = File(...)):

    file_path = file.filename

    with open(file_path, "wb") as f:
        f.write(await file.read())

    # READ PDF
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    # print("========== PDF TEXT ==========")
    # print(text)

    # IF EMPTY
    if not text.strip():

        return {
            "message": "Không đọc được text trong PDF",
            "filename": file.filename
        }

    # CREATE CHUNKS
    chunks = create_chunks(text)

    print(f"TOTAL CHUNKS: {len(chunks)}")

    # SAVE VECTOR
    for idx, chunk in enumerate(chunks):

        embedding = model.encode(chunk).tolist()

        collection.add(
            ids=[str(uuid.uuid4())],
            embeddings=[embedding],
            documents=[chunk],
            metadatas=[{
                "source": file.filename,
                "chunk_id": idx
            }]
        )

    return {
        "message": "Upload thành công",
        "filename": file.filename,
        "chunks": len(chunks)
    }



@app.post("/ask")

def ask_pdf(data: QuestionRequest):

    question = data.question

    print("========== QUESTION ==========")
    print(question)

    question_embedding = model.encode(question).tolist()

    # VECTOR SEARCH
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3
    )

    print(results)

    documents = results["documents"][0]

    context = "\n".join(documents)

    # print("========== CONTEXT ==========")
    # print(context)

    # IF EMPTY
    if not context.strip():

        return {
            "question": question,
            "answer": "Không tìm thấy dữ liệu trong vector DB.",
            "sources": []
        }

    # PROMPT
    prompt = f"""
Bạn là AI assistant đọc tài liệu PDF.

Hãy trả lời dựa trên nội dung tài liệu dưới đây.

CONTEXT:
{context}

QUESTION:
{question}

Trả lời bằng tiếng Việt.
"""

    # OLLAMA
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    answer = response.json()["response"]

    # print("========== ANSWER ==========")
    # print(answer)

    return {
        "question": question,
        "answer": answer,
        "sources": results["metadatas"][0]
    }