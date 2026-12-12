from fastapi import APIRouter

from quantaspec.app.modules.chats.schemas import (
    ConversationRequest,
    AssistantResponse
)
from quantaspec.app.modules.chats.dependencies import ChatServiceDep

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=AssistantResponse)
async def chat(data: ConversationRequest, service: ChatServiceDep) -> AssistantResponse:
    return await service.reply(data)