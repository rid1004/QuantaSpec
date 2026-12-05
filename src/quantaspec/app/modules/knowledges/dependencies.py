from typing import Annotated

from fastapi import Depends

from quantaspec.app.db.session import SessionDep
from quantaspec.app.integrations.embeddings.dependencies import EmbeddingDep
from quantaspec.app.modules.knowledges.repositories import KnowledgeRepo
from quantaspec.app.modules.knowledges.services import KnowledgeService


def get_knowledge_repository(session: SessionDep) -> KnowledgeRepo:
    return KnowledgeRepo(session)


KnowledgeRepoDep = Annotated[
    KnowledgeRepo, Depends(get_knowledge_repository)
]


def get_knowledge_service(repo: KnowledgeRepoDep, embedder: EmbeddingDep) -> KnowledgeService:
    return KnowledgeService(repo, embedder)


KnowledgeServiceDep = Annotated[KnowledgeService, Depends(get_knowledge_service)]