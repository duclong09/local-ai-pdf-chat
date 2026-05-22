from pypdf import PdfReader
import requests

# đọc PDF
reader = PdfReader("test.pdf")

text = ""

for page in reader.pages:
    extracted = page.extract_text()

    if extracted:
        text += extracted

# giới hạn text tránh quá dài
text = text[:5000]

# prompt cho AI
prompt = f"""
Dưới đây là nội dung PDF:

{text}

Hãy tóm tắt nội dung chính bằng tiếng Việt.
"""

# gọi Ollama
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }
)

# in kết quả
print(response.json()["response"])