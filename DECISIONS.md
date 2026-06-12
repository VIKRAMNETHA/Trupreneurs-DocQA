# Architectural Decisions

## Decision 1: Ollama Instead of External APIs

### Choice

Use Ollama for both generation and embeddings.

### Reason

* Fully local deployment
* No API costs
* Better privacy
* Works offline
* Simpler assessment setup

### Models

* llama3.1:8b
* nomic-embed-text

---

## Decision 2: FAISS as Vector Store

### Choice

Use FAISS instead of managed vector databases.

### Reason

* Lightweight
* Local execution
* Fast similarity search
* Easy Docker deployment

### Tradeoff

* No persistence layer
* Limited metadata querying

---

## Decision 3: Celery + Redis

### Choice

Process documents asynchronously.

### Reason

Embedding generation and indexing can be expensive.

Benefits:

* Non-blocking API
* Better scalability
* Improved user experience

---

## Decision 4: FastAPI

### Choice

Use FastAPI as the API framework.

### Reason

* High performance
* Automatic OpenAPI documentation
* Strong typing with Pydantic
* Excellent developer experience

---

## Decision 5: Streamlit for Frontend

### Choice

Use Streamlit instead of React.

### Reason

* Faster development
* Ideal for demos and assessments
* Minimal frontend complexity

### Tradeoff

Less customizable than a full SPA.

---

## Decision 6: Local File Storage

### Choice

Store indexes and metadata on disk.

### Reason

* Simple implementation
* Easy debugging
* No additional infrastructure

### Tradeoff

Not suitable for large-scale production workloads.

---

## Decision 7: Retrieval-Augmented Generation

### Choice

Use RAG instead of sending full documents to the LLM.

### Reason

* Reduced context size
* Better answer quality
* Lower inference cost
* Improved scalability

---

## Decision 8: Containerized Deployment

### Choice

Docker Compose based deployment.

### Reason

* Environment consistency
* Easy local development
* Simple deployment workflow

---

## Future Architectural Enhancements

### Storage

* PostgreSQL
* Object Storage

### Search

* Hybrid Search
* BM25
* Reranking

### Infrastructure

* Kubernetes
* Horizontal Worker Scaling

### Security

* Authentication
* Authorization
* Rate Limiting

### Observability

* Prometheus
* Grafana
* OpenTelemetry
