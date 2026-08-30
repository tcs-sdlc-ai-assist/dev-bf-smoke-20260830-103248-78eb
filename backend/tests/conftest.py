"""Provide a real file-backed SQLite application fixture."""

from collections.abc import AsyncGenerator
import os
from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.database import Base, get_session
from app.main import app
from app.models.catalog import ContentType, Title


@pytest.fixture
async def session_factory(tmp_path: Path) -> AsyncGenerator[async_sessionmaker[AsyncSession], None]:
    """Yield a session factory using PostgreSQL when explicitly configured.

    Args:
        tmp_path: Pytest temporary directory for the default SQLite fallback.
    """
    database_url = os.getenv("TEST_DATABASE_URL", f"sqlite+aiosqlite:///{tmp_path / 'catalog-test.db'}")
    engine = create_async_engine(database_url)
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    factory = async_sessionmaker(engine, expire_on_commit=False)
    yield factory
    async with engine.begin() as connection:
        for table in reversed(Base.metadata.sorted_tables):
            await connection.execute(table.delete())
    await engine.dispose()


@pytest.fixture
async def seeded_session(session_factory: async_sessionmaker[AsyncSession]) -> AsyncGenerator[AsyncSession, None]:
    """Yield a session with published and unpublished catalog records."""
    async with session_factory() as session:
        session.add_all([
            Title(content_type=ContentType.MOVIE, name="Amber Tide", synopsis="A film.", release_year=2024, maturity_rating="PG", poster_portrait_url="https://example.com/a.jpg", poster_landscape_url="https://example.com/a-wide.jpg", trailer_manifest_url=None, genres=["Drama"], cast_members=["A"], directors=["D"], is_published=True),
            Title(content_type=ContentType.SERIES, name="Brass Sky", synopsis="A series.", release_year=2023, maturity_rating="TV-14", poster_portrait_url="https://example.com/b.jpg", poster_landscape_url="https://example.com/b-wide.jpg", trailer_manifest_url=None, genres=["Mystery"], cast_members=["B"], directors=["E"], is_published=True),
            Title(content_type=ContentType.MOVIE, name="Closed Room", synopsis="Hidden.", release_year=2025, maturity_rating="R", poster_portrait_url="https://example.com/c.jpg", poster_landscape_url="https://example.com/c-wide.jpg", trailer_manifest_url=None, genres=["Drama"], cast_members=["C"], directors=["F"], is_published=False),
        ])
        await session.commit()
        yield session


@pytest.fixture
async def client(session_factory: async_sessionmaker[AsyncSession], seeded_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """Yield an HTTP client whose app uses the temporary catalog database."""
    async def override_session() -> AsyncGenerator[AsyncSession, None]:
        async with session_factory() as session:
            yield session

    app.dependency_overrides[get_session] = override_session
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as test_client:
        yield test_client
    app.dependency_overrides.clear()
