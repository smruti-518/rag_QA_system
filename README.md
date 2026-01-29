# RAG-Based Question Answering System

## Overview
This project implements a Retrieval-Augmented Generation (RAG) based Question Answering system. Users can upload documents and ask questions based on the uploaded content. The system retrieves relevant document chunks using embeddings and generates answers using an LLM.

## Tech Stack
- FastAPI
- FAISS (Vector Store)
- Sentence Transformers (Embeddings)
- OpenAI API (LLM)
- PyPDF2 (PDF parsing)
- Pydantic (Request validation)

## Features
- Upload PDF and TXT documents
- Background document ingestion
- Chunking and embedding generation
- Similarity-based retrieval
- LLM-based answer generation
- Basic rate limiting

## Setup Instructions
```bash
git clone <your-repo-link>
cd rag-qa-system
pip install -r requirements.txt
uvicorn app.main:app --reload
