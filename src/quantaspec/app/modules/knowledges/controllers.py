import uuid
from typing import Annotated

from fastapi import APIRouter, Query, status

from quantaspec.app.modules.knowledges.dependencies import KnowledgeServiceDep
from quantaspec.app.modules.knowledges.schemas import (
    ChunkCreate,
    ChunkFilters,
    ChunkPage,
    ChunkRead,
    ChunkUpdate,
    IngestResult,
    SearchHit,
    SearchMode,
    Source,
)

router = APIRouter(prefix="/knowledge", tags=["knowledge"])



@router.post("/ingest", response_model=IngestResult)
async def ingest(service: KnowledgeServiceDep) -> IngestResult:
    return await service.ingest_all()

@router.get("/search", response_model=list[SearchHit])
async def search(
    service: KnowledgeServiceDep,
    q: Annotated[str, Query(min_length=2, max_length=200)],
    mode: SearchMode = SearchMode.HYBRID,
    source: Source | None = None,
    limit: Annotated[int, Query(ge=1, le=10)] = 3,
) -> list[SearchHit]:
    return await service.search(q, mode, source, limit)