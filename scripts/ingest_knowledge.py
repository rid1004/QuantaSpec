import asyncio
import logging

from quantaspec.app.db.session import SessionLocal, engine
from quantaspec.app.integrations.embeddings.dependencies import get_embedding_client
from quantaspec.app.modules.knowledges.repositories import KnowledgeRepo
from quantaspec.app.modules.knowledges.services import KnowledgeService


def show_item(source: str, title: str) -> None:
    print(f"\n{source:<8} {title}")


async def main() -> None:
    async with SessionLocal() as session:
        service = KnowledgeService(KnowledgeRepo(session), get_embedding_client())
        result = await service.ingest_all(on_item=show_item)
        await session.commit()

    print(f"\nStored {result.total} chunks.")
    await engine.dispose()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    asyncio.run(main())