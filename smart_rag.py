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
# 2. Smart Chunking
# =========================

paragraphs = text.split("\n\n")

chunks = []

current_chunk = ""

max_chunk_size = 1000

for paragraph in paragraphs:

    if len(current_chunk) + len(paragraph) < max_chunk_size:
        current_chunk += paragraph + "\n\n"
    else:
        chunks.append(current_chunk)
        current_chunk = paragraph + "\n\n"

if current_chunk:
    chunks.append(current_chunk)

print(f"Total smart chunks: {len(chunks)}")

# =========================
# 3. Embedding Model
# =========================

model = SentenceTransformer("all-MiniLM-L6-v2")

# =========================
# 4. ChromaDB
# =========================

client = chromadb.Client()

collection_name = "smart_pdf_rag"

# delete collection cũ nếu tồn tại
try:
    client.delete_collection(collection_name)
except:
    pass

collection = client.create_collection(collection_name)

# =========================
# 5. Save embeddings
# =========================

for idx, chunk in enumerate(chunks):

    embedding = model.encode(chunk).tolist()

    collection.add(
        ids=[str(idx)],
        embeddings=[embedding],
        documents=[chunk]
    )

print("Saved smart chunks to ChromaDB")

# =========================
# 6. Chat loop
# =========================

while True:

    question = input("\nQuestion (exit để thoát): ")

    if question.lower() == "exit":
        break

    question_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3
    )

    context = "\n".join(results["documents"][0])

    # =========================
    # 7. Prompt Engineering
    # =========================

    prompt = f"""
Bạn là AI assistant đọc tài liệu PDF.

Chỉ được trả lời dựa trên context dưới đây.

Nếu không tìm thấy thông tin thì nói:
"Tôi không tìm thấy thông tin trong tài liệu."

CONTEXT:
{context}

QUESTION:
{question}

Trả lời bằng tiếng Việt.
"""

    # =========================
    # 8. Call Ollama
    # =========================

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    answer = response.json()["response"]

    # =========================
    # 9. Output
    # =========================

    print("\n===== ANSWER =====\n")

    print(answer)