"""
ARQ background worker
Handles async document ingestion: download → chunk → embed → store vectors
"""

from arq.connections import RedisSettings
from core import settings


async def ingest_document(ctx: dict, document_id: int, workspace_id: int) -> None:
    """
    Process a document upload:
    1. Update Document status → processing
    2. Download file from storage
    3. Extract text (PDF/DOCX/TXT)
    4. Chunk via RecursiveCharacterTextSplitter (1000 tokens, 10% overlap)
    5. Embed chunks via OpenAI text-embedding-3-small
    6. Store DocumentChunk rows with pgvector embeddings
    7. Update Document status → indexed (or error on failure)
    """
    # TODO: implement ingestion pipeline
    pass


class WorkerSettings:
    functions = [ingest_document]
    redis_settings = RedisSettings.from_dsn(settings.redis_url)
    max_jobs = 10
    job_timeout = 300  # 5 minutes per job
