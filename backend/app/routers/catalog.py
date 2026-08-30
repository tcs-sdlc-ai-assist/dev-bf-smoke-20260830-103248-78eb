"""Serve public catalog discovery endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.repositories.catalog_repository import CatalogRepository
from app.schemas.catalog import CatalogTitle, CatalogTitlePage
from app.services.catalog_service import CatalogService

router = APIRouter(prefix="/api/v1/catalog", tags=["catalog"])


def get_catalog_service(session: Annotated[AsyncSession, Depends(get_session)]) -> CatalogService:
    """Build a request-scoped catalog service.

    Args:
        session: Request database session.

    Returns:
        A catalog service backed by the request session.
    """
    return CatalogService(CatalogRepository(session))


@router.get("/titles", response_model=CatalogTitlePage, status_code=status.HTTP_200_OK, summary="List published titles")
async def list_titles(
    service: Annotated[CatalogService, Depends(get_catalog_service)],
    limit: Annotated[int, Query(ge=1, le=50)] = 12,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> CatalogTitlePage:
    """Return a paginated collection of published streaming titles.

    Args:
        service: Catalog application service.
        limit: Maximum number of titles.
        offset: Number of titles to omit before the page.
    """
    return await service.list_titles(limit, offset)


@router.get("/titles/{title_id}", response_model=CatalogTitle, status_code=status.HTTP_200_OK, summary="Get a published title")
async def get_title(
    title_id: str, service: Annotated[CatalogService, Depends(get_catalog_service)]
) -> CatalogTitle:
    """Return one published title or a not-found response.

    Args:
        title_id: Public title UUID string.
        service: Catalog application service.

    Raises:
        HTTPException: When the title is not published or does not exist.
    """
    title = await service.get_title(title_id)
    if title is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Title not found.")
    return title
