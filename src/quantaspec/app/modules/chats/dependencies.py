from typing import Annotated
from fastapi import Depends

from quantaspec.app.integrations.llm.dependencies import LLMDep
from quantaspec.app.modules.catalogs.dependencies import ProductServiceDep
from quantaspec.app.modules.chats.services import ChatService
from quantaspec.app.modules.knowledges.dependencies import KnowledgeServiceDep


def get_chat_service(llm: LLMDep,products: ProductServiceDep,knowledge: KnowledgeServiceDep,) -> ChatService:
    return ChatService(llm, products,knowledge)


ChatServiceDep = Annotated[ChatService, Depends(get_chat_service)]