import os
import json
import uuid

from fastapi import FastAPI
from fastapi import HTTPException

from app.schemas import (
    IngestRequest,
    IngestResponse,
    AskRequest,
    AskResponse,
    StatusResponse
)

from app.worker import (
    process_document
)

from app.rag import (
    answer_question
)

app = FastAPI(
    title="Trupreneurs DocQA Worker",
    version="1.0.0"
)


@app.get("/")
def root():

    return {
        "service": "trupreneurs-docqa-worker",
        "status": "running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post(
    "/ingest",
    response_model=IngestResponse
)
def ingest_document(
    request: IngestRequest
):

    if not os.path.exists(
        request.file_path
    ):

        raise HTTPException(
            status_code=404,
            detail="File not found."
        )

    job_id = str(
        uuid.uuid4()
    )

    process_document.delay(
        job_id,
        request.file_path
    )

    return IngestResponse(
        job_id=job_id
    )


@app.post(
    "/ask",
    response_model=AskResponse
)
def ask_document(
    request: AskRequest
):

    try:

        result = answer_question(
            request.job_id,
            request.question
        )

        return AskResponse(
            answer=result["answer"],
            sources=result["sources"]
        )

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=str(exc)
        )


@app.get(
    "/status/{job_id}",
    response_model=StatusResponse
)
def status(
    job_id: str
):

    status_file = os.path.join(
        "storage",
        job_id,
        "status.json"
    )

    if not os.path.exists(
        status_file
    ):

        return StatusResponse(
            job_id=job_id,
            status="not_found"
        )

    with open(
        status_file
    ) as file:

        data = json.load(
            file
        )

    return StatusResponse(
        job_id=job_id,
        status=data["status"]
    )