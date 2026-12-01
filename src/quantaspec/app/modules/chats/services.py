from typing import Any

from quantaspec.app.integrations.llm.base import ChatMessage, LLMProvider
from quantaspec.app.modules.catalogs.services import ProductService
from quantaspec.app.modules.chats.prompts import SYSTEM_PROMPT
from quantaspec.app.modules.chats.schemas import AssistantResponse, ConversationRequest
from quantaspec.app.modules.chats.tools import TOOLS, execute_tool

class ChatService:
    def __init__(self,llm: LLMProvider,products: ProductService
    ) -> None:
        self.llm = llm
        self.products = products

    async def reply(self, data: ConversationRequest) -> AssistantResponse:
        messages = [*data.history, ChatMessage(role="user", content=data.content)]
        result = await self.llm.chat_with_tools(
            system=SYSTEM_PROMPT,
            messages=messages,
            tools=TOOLS,
            run_tool=self.run_tool,
        )
        return AssistantResponse(reply=result.text, tool_calls=result.tool_calls)

    async def run_tool(self, name: str, args: dict[str, Any]) -> dict[str, Any]:
        return await execute_tool(self.products, name, args)