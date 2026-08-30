"""Query persisted catalog records."""

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.catalog import Title


class CatalogRepository:
    """Read published titles from the catalog store."""

    def __init__(self, session: AsyncSession) -> None:
        """Initialize the repository with a request-scoped session.

        Args:
            session: Active asynchronous database session.
        """
        self._session = session

    async def list_published(self, limit: int, offset: int) -> tuple[list[Title], int]:
        """Return one stable page and total count of published titles.

        Args:
            limit: Maximum records to return.
            offset: Number of records to skip.
        """
        criteria = Title.is_published.is_(True)
        total = await self._session.scalar(select(func.count()).select_from(Title).where(criteria))
        result = await self._session.scalars(
            select(Title).where(criteria).order_by(Title.name.asc()).limit(limit).offset(offset)
        )
        return list(result), total or 0

    async def get_published(self, title_id: str) -> Title | None:
        """Return a published title by identifier when it exists.

        Args:
            title_id: Public title UUID string.
        """
        try:
            parsed_title_id = UUID(title_id)
        except ValueError:
            return None
        return await self._session.scalar(
            select(Title).where(Title.title_id == parsed_title_id, Title.is_published.is_(True))
        )
