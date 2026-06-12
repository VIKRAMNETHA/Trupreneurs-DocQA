import os
import faiss
import fitz
import pickle
import requests
import numpy as np

from typing import Dict, List

STORAGE_DIR = os.getenv(
    "STORAGE_DIR",
    "storage"
)

OLLAMA_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://host.docker.internal:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.1:8b"
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "nomic-embed-text"
)

TOP_K = int(
    os.getenv(
        "TOP_K",
        "5"
    )
)


def extract_pdf_text(
    pdf_path: str
) -> List[Dict]:

    document = fitz.open(pdf_path)

    pages = []

    for page_number in range(len(document)):

        page = document.load_page(
            page_number
        )

        text = page.get_text().strip()

        if text:

            pages.append(
                {
                    "page": page_number + 1,
                    "text": text
                }
            )

    document.close()

    return pages


def chunk_text(
    pages,
    chunk_size=1000,
    overlap=200
):

    chunks = []

    for page in pages:

        text = page["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunks.append(
                {
                    "page": page["page"],
                    "text": text[start:end]
                }
            )

            start += (
                chunk_size - overlap
            )

    return chunks


def get_embedding(
    text: str
):

    response = requests.post(
        f"{OLLAMA_URL}/api/embeddings",
        json={
            "model": EMBEDDING_MODEL,
            "prompt": text
        },
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    return np.array(
        data["embedding"],
        dtype=np.float32
    )


def generate_embeddings(
    chunks
):

    vectors = []

    for chunk in chunks:

        vectors.append(
            get_embedding(
                chunk["text"]
            )
        )

    vectors = np.array(
        vectors,
        dtype=np.float32
    )

    faiss.normalize_L2(
        vectors
    )

    return vectors


def save_index(
    job_id,
    vectors,
    metadata
):

    directory = os.path.join(
        STORAGE_DIR,
        job_id
    )

    os.makedirs(
        directory,
        exist_ok=True
    )

    index = faiss.IndexFlatIP(
        vectors.shape[1]
    )

    index.add(vectors)

    faiss.write_index(
        index,
        os.path.join(
            directory,
            "index.faiss"
        )
    )

    with open(
        os.path.join(
            directory,
            "metadata.pkl"
        ),
        "wb"
    ) as file:

        pickle.dump(
            metadata,
            file
        )


def load_index(
    job_id
):

    directory = os.path.join(
        STORAGE_DIR,
        job_id
    )

    index = faiss.read_index(
        os.path.join(
            directory,
            "index.faiss"
        )
    )

    with open(
        os.path.join(
            directory,
            "metadata.pkl"
        ),
        "rb"
    ) as file:

        metadata = pickle.load(
            file
        )

    return index, metadata


def retrieve_context(
    job_id,
    question
):

    index, metadata = load_index(
        job_id
    )

    query_vector = np.array(
        [
            get_embedding(
                question
            )
        ],
        dtype=np.float32
    )

    faiss.normalize_L2(
        query_vector
    )

    _, indices = index.search(
        query_vector,
        TOP_K
    )

    results = []

    for idx in indices[0]:

        if idx < len(metadata):

            results.append(
                metadata[idx]
            )

    return results


def ask_ollama(
    prompt: str
):

    response = requests.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.1
            }
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"]


def answer_question(
    job_id,
    question
):

    chunks = retrieve_context(
        job_id,
        question
    )

    context = "\n\n".join(
        chunk["text"]
        for chunk in chunks
    )

    prompt = f"""
You are a document question answering assistant.

Use ONLY the provided context.

If the answer is not found in the context,
respond exactly:

Answer not found in document.

Context:
{context}

Question:
{question}

Answer:
"""

    answer = ask_ollama(
        prompt
    )

    return {
        "answer": answer,
        "sources": chunks
    }