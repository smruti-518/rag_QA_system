from sentence_transformers import SentenceTransformer
from app.vector_store import add_embeddings
from PyPDF2 import PdfReader

model = SentenceTransformer("all-MiniLM-L6-v2")

def ingest_document(file):
    text = ""

    if file.filename.endswith(".pdf"):
        reader = PdfReader(file.file)
        for page in reader.pages:
            text += page.extract_text()
    else:
        text = file.file.read().decode("utf-8")

    chunks = chunk_text(text)
    embeddings = model.encode(chunks)

    add_embeddings(chunks, embeddings)
def chunk_text(text, size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks
