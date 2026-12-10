from fastapi.routing import APIRouter

from quantaspec.app.modules.catalogs.controllers import router as product_router
from quantaspec.app.modules.chats.controllers import router as chat_router
from quantaspec.app.modules.knowledges.controllers import router as knowledge_router
from quantaspec.app.modules.users.controllers import router as auth_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(product_router)
api_router.include_router(chat_router)
api_router.include_router(knowledge_router)
api_router.include_router(auth_router)