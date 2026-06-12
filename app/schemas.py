from pydantic import BaseModel
from typing import List


class IngestRequest(BaseModel):
    file_path: str


class IngestResponse(BaseModel):
    job_id: str


class AskRequest(BaseModel):
    job_id: str
    question: str


class SourceResponse(BaseModel):
    page: int
    text: str


class AskResponse(BaseModel):
    answer: str
    sources: List[SourceResponse]


class StatusResponse(BaseModel):
    job_id: str
    status: str