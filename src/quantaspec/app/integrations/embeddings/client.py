import logging
import time
import httpx
from google import genai
from google.genai.types import EmbedContentConfig

logger = logging.getLogger("uvicorn.error")
EMBEDDING_DIM = 768
QUERY_PREFIX = "task: search result | query: "

class EmbeddingClient:
    def __init__(self) -> None:
        self.client = genai.Client()
        self.model = "gemini-embedding-001"

    async def embed(self, text: str,task_type: str = 'RETRIEVAL_DOCUMENT') -> list[float]:
        preview = text[:80].replace("\n", " ")
        dots = "..." if len(text) > 80 else ""
        logger.info(f'[embedding] -> model: "{preview}{dots}"')
        started = time.perf_counter()

        response = self.client.models.embed_content(
            model = self.model,
            contents = text,
            config= EmbedContentConfig(
                task_type=task_type,
                output_dimensionality=EMBEDDING_DIM
            ),
        )
        vector = response.embeddings[0].values

        ms = (time.perf_counter() - started) * 1000
        first = ", ".join(str(round(n, 4)) for n in vector[:5])
        logger.info(
            f"[embedding] <- model return {len(vector)} nums:[{first}, ...] in {ms:.0f} ms"
        )
        return vector

    async def embed_query(self, question: str) -> list[float]:
        return await self.embed(QUERY_PREFIX + question,task_type="RETRIEVAL_QUERY")

    async def embed_document(self, title: str, text: str) -> list[float]:
        return await self.embed(f"title: {title} | text: {text}",task_type='RETRIEVAL_DOCUMENT')
