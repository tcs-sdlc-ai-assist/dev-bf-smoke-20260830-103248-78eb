"""Provide asynchronous SQLAlchemy database resources."""

from collections.abc import AsyncGenerator
from pathlib import Path

from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from app.core.config import settings


def _prepare_sqlite_path(database_url: str) -> None:
    """Create the parent directory for a file-backed SQLite URL.

    Args:
        database_url: Database connection URL to inspect.
    """
    url = make_url(database_url)
    if url.drivername.startswith("sqlite") and url.database and url.database != ":memory:":
        Path(url.database).parent.mkdir(parents=True, exist_ok=True)


class Base(DeclarativeBase):
    """Define the declarative base for all persistence models."""


_prepare_sqlite_path(settings.resolved_database_url)
engine = create_async_engine(
    settings.resolved_database_url,
    connect_args={"check_same_thread": False} if settings.resolved_database_url.startswith("sqlite") else {},
)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Yield and close a database session for a request."""
    async with SessionLocal() as session:
        yield session


async def create_development_schema() -> None:
    """Create tables for development SQLite and compose Postgres environments."""
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)


async def dispose_engine() -> None:
    """Release pooled database connections."""
    await engine.dispose()
