
import faiss
import numpy as np

index = faiss.IndexFlatL2(384)
documents = []

def add_embeddings(chunks, embeddings):
    global documents
    documents.extend(chunks)
    index.add(np.array(embeddings).astype("float32"))

def search(query_embedding, k=3):
    distances, indices = index.search(query_embedding, k)
    return [documents[i] for i in indices[0]]
