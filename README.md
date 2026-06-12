# Trupreneurs Document Question Answering System

## Overview

This project is a production-style Document Question Answering (DocQA) system built using FastAPI, Celery, Redis, FAISS, Ollama, and Streamlit.

The system allows users to:

* Upload PDF documents
* Process documents asynchronously
* Generate vector embeddings using Ollama
* Store embeddings in FAISS
* Ask questions about uploaded documents
* Retrieve grounded answers with source context

The solution is fully local and does not depend on external LLM APIs.

---

## Architecture

```text
Streamlit UI
      |
      v
FastAPI API
      |
      v
Celery Worker
      |
      v
PDF Extraction
      |
      v
Ollama Embeddings
(nomic-embed-text)
      |
      v
FAISS Vector Store
      |
      v
Ollama LLM
(llama3.1:8b)
```

---

## Technology Stack

### Backend

* FastAPI
* Celery
* Redis

### Retrieval

* FAISS
* PyMuPDF

### AI Models

* Ollama
* llama3.1:8b
* nomic-embed-text

### Frontend

* Streamlit

### Containerization

* Docker
* Docker Compose

---

## Features

### Document Ingestion

* PDF text extraction
* Intelligent chunking
* Embedding generation
* FAISS indexing

### Question Answering

* Semantic retrieval
* Context-aware prompting
* Grounded responses
* Source attribution

### Async Processing

* Celery background workers
* Redis task queue
* Job status tracking

---

## Running the Project

### Start Ollama

```bash
ollama serve
```

### Download Models

```bash
ollama pull llama3.1:8b
ollama pull nomic-embed-text
```

### Build Containers

```bash
docker compose build --no-cache
```

### Start Services

```bash
docker compose up
```

---

## Endpoints

### Health Check

```http
GET /health
```

### Ingest Document

```http
POST /ingest
```

### Ask Question

```http
POST /ask
```

### Check Status

```http
GET /status/{job_id}
```

---

## UI

Streamlit:

```text
http://localhost:8501
```

FastAPI Swagger:

```text
http://localhost:8000/docs
```

---

## Future Improvements

* PostgreSQL metadata storage
* Hybrid Search (BM25 + Vector Search)
* Reranking Layer
* Multi-document support
* Authentication
* UploadFile API support
* Observability and metrics
* Kubernetes deployment

---

## Author

Vikram Guntuka