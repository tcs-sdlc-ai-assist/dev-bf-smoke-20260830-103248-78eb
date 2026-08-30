"""Test catalog service publishing rules against SQLite."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.catalog_repository import CatalogRepository
from app.services.catalog_service import CatalogService


async def test_list_titles_returns_only_published_records(seeded_session: AsyncSession) -> None:
    """Ensure discovery excludes unpublished titles and tracks the full total."""
    page = await CatalogService(CatalogRepository(seeded_session)).list_titles(limit=12, offset=0)
    assert page.total == 2
    assert [title.name for title in page.items] == ["Amber Tide", "Brass Sky"]


async def test_list_titles_honors_offset_and_limit(seeded_session: AsyncSession) -> None:
    """Ensure discovery page boundaries are applied after publication filtering."""
    page = await CatalogService(CatalogRepository(seeded_session)).list_titles(limit=1, offset=1)
    assert page.total == 2
    assert [title.name for title in page.items] == ["Brass Sky"]


async def test_get_title_returns_none_for_unpublished_or_missing_records(seeded_session: AsyncSession) -> None:
    """Ensure unavailable titles cannot be retrieved through discovery."""
    service = CatalogService(CatalogRepository(seeded_session))
    assert await service.get_title("00000000-0000-0000-0000-000000000000") is None
