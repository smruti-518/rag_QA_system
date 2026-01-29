from sentence_transformers import SentenceTransformer
from app.vector_store import search
import openai

model = SentenceTransformer("all-MiniLM-L6-v2")

def answer_question(question):
    query_emb = model.encode([question])
    contexts = search(query_emb)

    prompt = f"""
    Answer using the context below:

    {contexts}

    Question: {question}
    """

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
