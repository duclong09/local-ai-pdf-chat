from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb
import requests

# =========================
# 1. Đọc PDF
# =========================

reader = PdfReader("test.pdf")

text = ""

for page in reader.pages:
    extracted = page.extract_text()

    if extracted:
        text += extracted

# =========================
# 2. Chunk text
# =========================

chunk_size = 500

chunks = []

for i in range(0, len(text), chunk_size):
    chunk = text[i:i + chunk_size]
    chunks.append(chunk)

print(f"Total chunks: {len(chunks)}")

# =========================
# 3. Embedding model
# =========================

model = SentenceTransformer("all-MiniLM-L6-v2")

# =========================
# 4. ChromaDB
# =========================

client = chromadb.Client()

collection = client.create_collection("pdf_rag")

# =========================
# 5. Save chunks vào vector DB
# =========================

for idx, chunk in enumerate(chunks):

    embedding = model.encode(chunk).tolist()

    collection.add(
        ids=[str(idx)],
        embeddings=[embedding],
        documents=[chunk]
    )

print("Saved to ChromaDB")

# =========================
# 6. User question
# =========================

question = input("Question: ")

question_embedding = model.encode(question).tolist()

results = collection.query(
    query_embeddings=[question_embedding],
    n_results=3
)

context = "\n".join(results["documents"][0])

# =========================
# 7. Prompt cho local AI
# =========================

prompt = f"""
Dựa trên nội dung tài liệu dưới đây:

{context}

Hãy trả lời câu hỏi:

{question}

Trả lời bằng tiếng Việt.
"""

# =========================
# 8. Gọi Ollama
# =========================

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }
)

# =========================
# 9. Output
# =========================

print("\n===== ANSWER =====\n")

print(response.json()["response"])