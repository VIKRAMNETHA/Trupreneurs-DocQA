import os
import json

from celery import Celery

from app.rag import (
    extract_pdf_text,
    chunk_text,
    generate_embeddings,
    save_index
)

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://redis:6379/0"
)

STORAGE_DIR = os.getenv(
    "STORAGE_DIR",
    "storage"
)

celery_app = Celery(
    "worker",
    broker=REDIS_URL,
    backend=REDIS_URL
)


def update_status(
    job_id: str,
    status: str
):

    directory = os.path.join(
        STORAGE_DIR,
        job_id
    )

    os.makedirs(
        directory,
        exist_ok=True
    )

    with open(
        os.path.join(
            directory,
            "status.json"
        ),
        "w"
    ) as file:

        json.dump(
            {"status": status},
            file
        )


@celery_app.task
def process_document(
    job_id: str,
    file_path: str
):

    update_status(
        job_id,
        "processing"
    )

    try:

        pages = extract_pdf_text(
            file_path
        )

        chunks = chunk_text(
            pages
        )

        vectors = generate_embeddings(
            chunks
        )

        save_index(
            job_id,
            vectors,
            chunks
        )

        update_status(
            job_id,
            "completed"
        )

        return {
            "job_id": job_id,
            "status": "completed"
        }

    except Exception:

        update_status(
            job_id,
            "failed"
        )

        raise