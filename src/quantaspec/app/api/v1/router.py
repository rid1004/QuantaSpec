from fastapi.routing import APIRouter

from quantaspec.app.modules.catalogs.controllers import router as product_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(product_router)