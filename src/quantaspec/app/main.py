from fastapi import Depends, FastAPI
from sqlalchemy import text
from quantaspec.app.core.config import Settings,get_settings
from quantaspec.app.db.session import SessionDep
from quantaspec.app.api.v1.router import api_router
from quantaspec.app.core.exceptions.handlers import register_exception_handlers
from contextlib import asynccontextmanager
from quantaspec.app.mcp.server import mcp_asgi_app, session_manager
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from fastapi.responses import FileResponse

# main.py is at <root>/src/quantaspec/app/main.py -> parents[3] is <root>
BASE_DIR = Path(__file__).resolve().parents[3]
INDEX_HTML = BASE_DIR / "frontend" / "index.html"



@asynccontextmanager
async def lifespan(_: FastAPI):
    async with session_manager.run():
        yield

app = FastAPI(title=get_settings().APP_NAME,lifespan=lifespan)
register_exception_handlers(app)
app.include_router(api_router)
app.add_route("/mcp", mcp_asgi_app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "null",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5500",
        "http://127.0.0.1:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get('/')
async def root(settings: Settings = Depends(get_settings)):
    return {'message': 'Welecome to QuntaSpec'}

@app.get("/ui", response_class=FileResponse)
async def serve_ui():
    return FileResponse(INDEX_HTML)

@app.get('/health')
async def health(settings: Settings = Depends(get_settings)):
    return {'status':"ok" , 'app': settings.APP_NAME}

@app.get("/health/db")
async def health_db(session: SessionDep) -> dict[str, str]:
    result = await session.execute(text("SELECT version();"))
    version = result.scalar_one()

    ext = await session.execute(
        text("SELECT extname FROM pg_extension WHERE extname = 'vector';")
    )
    has_vector = ext.scalar_one_or_none() is not None

    return {
        "database": "connected",
        "version": version,
        "has_vector": "yes" if has_vector else "no",
    }