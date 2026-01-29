from fastapi import FastAPI, UploadFile, BackgroundTasks
from app.ingest import ingest_document
from app.rag import answer_question
from app.schemas import QuestionRequest
from time import time

app = FastAPI()

@app.post("/upload")
async def upload_doc(
    file: UploadFile,
    background_tasks: BackgroundTasks
):
    background_tasks.add_task(ingest_document, file)
    return {"message": "Document ingestion started"}

@app.post("/ask")
async def ask_question(req: QuestionRequest):
    answer = answer_question(req.question)
    return {"answer": answer}
requests = {}

def rate_limit(ip):
    now = time()
    if ip in requests and now - requests[ip] < 60:
        return False
    requests[ip] = now
    return True