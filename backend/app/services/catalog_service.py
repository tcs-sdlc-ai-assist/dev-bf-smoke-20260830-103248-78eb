"""Apply catalog discovery business rules."""

from app.repositories.catalog_repository import CatalogRepository
from app.schemas.catalog import CatalogTitle, CatalogTitlePage


class CatalogService:
    """Expose only public, published catalog metadata."""

    def __init__(self, repository: CatalogRepository) -> None:
        """Initialize the service with a catalog repository.

        Args:
            repository: Repository that reads title data.
        """
        self._repository = repository

    async def list_titles(self, limit: int, offset: int) -> CatalogTitlePage:
        """Return a bounded page of published titles.

        Args:
            limit: Maximum result count.
            offset: Number of records to skip.
        """
        titles, total = await self._repository.list_published(limit, offset)
        return CatalogTitlePage(
            items=[CatalogTitle.model_validate(title) for title in titles], total=total
        )

    async def get_title(self, title_id: str) -> CatalogTitle | None:
        """Return a published title when available.

        Args:
            title_id: Public title UUID string.
        """
        title = await self._repository.get_published(title_id)
        return CatalogTitle.model_validate(title) if title else None
