# AI PDF Chat Assistant 🚀

AI PDF Chat Assistant là hệ thống hỏi đáp tài liệu PDF sử dụng:

- FastAPI
- Ollama
- ChromaDB
- Sentence Transformers
- Next.js
- TailwindCSS

Người dùng có thể:

✅ Upload PDF  
✅ AI đọc nội dung PDF  
✅ Hỏi đáp bằng tiếng Việt  
✅ RAG (Retrieval Augmented Generation)  
✅ Local AI với Ollama  
✅ Chat UI giống ChatGPT  

---

# Demo UI

## Chat Interface

- Upload PDF
- Ask anything
- AI trả lời theo nội dung tài liệu

---

# Tech Stack

## Backend

- FastAPI
- ChromaDB
- Sentence Transformers
- Ollama
- pypdf

## Frontend

- Next.js 15
- TypeScript
- TailwindCSS

---

# Project Structure

```bash
project/
│
├── app.py
├── chroma_db/
│
├── pdf-chat-ui/
│   ├── src/
│   │
│   ├── app/
│   ├── components/
│   ├── hooks/
│   ├── services/
│   ├── types/
│   └── utils/
```

---

# Installation

# 1. Clone project

```bash
git clone YOUR_GITHUB_URL
```

---

# 2. Backend Setup

## Create venv

```bash
python -m venv venv
```

---

## Activate venv

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## Install dependencies

```bash
pip install fastapi uvicorn pypdf sentence-transformers chromadb requests python-multipart
```

---

# 3. Install Ollama

Download:

https://ollama.com

---

# Pull model

```bash
ollama pull llama3.2
```

---

# Run Ollama

```bash
ollama serve
```

---

# Run Backend

```bash
uvicorn app:app --reload
```

Swagger:

```txt
http://127.0.0.1:8000/docs
```

---

# 4. Frontend Setup

```bash
cd pdf-chat-ui
```

Install:

```bash
npm install
```

Run:

```bash
npm run dev
```

Frontend:

```txt
http://localhost:3000
```

---

# Features

## Upload PDF

User upload tài liệu PDF.

---

## RAG Pipeline

PDF
↓
Chunking
↓
Embedding
↓
ChromaDB
↓
Vector Search
↓
Ollama
↓
AI Answer

---

# API

## Upload PDF

```http
POST /upload
```

---

## Ask PDF

```http
POST /ask
```

Body:

```json
{
  "question": "Tài liệu nói gì?"
}
```

---

# Future Improvements

- OCR PDF Scan
- Chat History
- Multi PDF Support
- Streaming Response
- Authentication
- Docker Deployment
- Memory Conversation
- Sidebar Chat History

---

# Author

Developed by Logan 🚀