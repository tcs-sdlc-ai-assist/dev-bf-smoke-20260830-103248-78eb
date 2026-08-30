"""Create the FastAPI application for catalog discovery."""

from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import SessionLocal, create_development_schema, dispose_engine
from app.core.seed import seed_database
from app.routers.catalog import router as catalog_router
from app.routers.playback import router as playback_router


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Initialize local schema and seeded data, then release DB resources."""
    await create_development_schema()
    if settings.seed_on_startup:
        async with SessionLocal() as session:
            await seed_database(session)
    yield
    await dispose_engine()


app = FastAPI(title="Lantern Catalog API", version="0.1.0", description="Published streaming catalog discovery.", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origin_list, allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"])
app.include_router(catalog_router)
app.include_router(playback_router)


@app.get("/api/health", status_code=200, summary="Check process health")
async def health() -> dict[str, str]:
    """Return a database-independent liveness response."""
    return {"status": "ok"}
