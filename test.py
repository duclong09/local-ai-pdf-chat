import requests

url = "http://localhost:11434/api/generate"

payload = {
    "model": "llama3.2",
    "prompt": "OCR là gì?",
    "stream": False
}

response = requests.post(url, json=payload)

print(response.json()["response"])