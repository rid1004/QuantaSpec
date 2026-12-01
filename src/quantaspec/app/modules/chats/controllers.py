from fastapi import APIRouter

from quantaspec.app.modules.chats.schemas import (
    ConversationRequest,
    AssistantResponse
)

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=AssistantResponse)
async def chat(data: ConversationRequest,service : AssistantResponse):
    return await service.reply(data)