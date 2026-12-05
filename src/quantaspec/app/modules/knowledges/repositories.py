import uuid

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from quantaspec.app.modules.catalogs.models import Product
from quantaspec.app.modules.knowledges.models import KnowledgeChunk


class KnowledgeRepo:
    def __init__(self,session: AsyncSession):
        self.db_session = session

    async def replace_all(self,chunks: list[KnowledgeChunk]):
        await self.db_session.execute(delete(KnowledgeChunk))
        self.db_session.add_all(chunks)
        await self.db_session.flush()

    async def save(self,chunk: KnowledgeChunk):
        chunk.updated_at = func.now()
        await self.db_session.flush()
        await self.db_session.refresh(chunk)
        return chunk

    async def add(self,chunk: KnowledgeChunk):
        self.db_session.add(chunk)
        return await self.save(chunk)

    async def get(self,chunk_id: uuid.uuid4):
        return await self.db_session.get(KnowledgeChunk,chunk_id)

    async def list_chunks(self,src: str|None,page: int, page_size: int):
        base = select(KnowledgeChunk)
        if src:
            base = base.where(KnowledgeChunk.source == src)
        total = await self.db_session.scalars(
            select(func.count()).select_from(base.subquery())

        )
        stmt = (
            base.order_by(KnowledgeChunk.created_at.desc(), KnowledgeChunk.id)
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        items = (await self.db_session.scalars(stmt)).all()
        return list(items), total or 0

    async def delete(self, chunk: KnowledgeChunk):
        await self.db_session.delete(chunk)
        await self.db_session.flush()

    async def active_products(self):
        stmt = select(Product).where(Product.is_active.is_(True))
        return list((await self.db_session.scalars(stmt)).all())

    async def keyword_search(self, query: str, source: str | None, limit: int):
        document = func.to_tsvector(
            "english", KnowledgeChunk.title + " " + KnowledgeChunk.content
        )
        words = func.websearch_to_tsquery("english", query)
        score = func.ts_rank(document, words)
        stmt = (
            select(KnowledgeChunk, score)
            .where(document.op("@@")(words))
            .order_by(score.desc())
            .limit(limit)
        )
        if source:
            stmt = stmt.where(KnowledgeChunk.source == source)
        return [(chunk, s) for chunk, s in (await self.db_session.execute(stmt)).all()]

    async def semantic_search(self, vector: list[float], source: str | None, limit: int):
        distance = KnowledgeChunk.embedding.cosine_distance(vector)
        stmt = select(KnowledgeChunk, 1 - distance).order_by(distance).limit(limit)
        if source:
            stmt = stmt.where(KnowledgeChunk.source == source)
        return [(chunk, s) for chunk, s in (await self.db_session.execute(stmt)).all()]