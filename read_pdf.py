from pypdf import PdfReader

reader = PdfReader("test.pdf")

text = ""

for page in reader.pages:
    extracted = page.extract_text()
    
    if extracted:
        text += extracted

print(text[:5000])