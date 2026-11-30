from typing import Any

from quantaspec.app.integrations.llm.base import ChatMessage, LLMProvider
from quantaspec.app.modules.catalogs.services import ProductService
from quantaspec.app.modules.chats.prompts import ASSISTANT_PROMPT
from quantaspec.app.modules.chats.schemas import AssistantResponse, ConversationRequest
from quantaspec.app.modules.chats.tools import TOOLS, execute_tool
from quantaspec.app.modules.knowledge.services import KnowledgeService
