"""Define public catalog response schemas."""

from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.models.catalog import ContentType


class CatalogTitle(BaseModel):
    """Represent one public catalog title."""

    title_id: UUID
    content_type: ContentType
    name: str
    synopsis: str
    release_year: int
    maturity_rating: str
    poster_portrait_url: str
    poster_landscape_url: str
    trailer_manifest_url: str | None
    genres: list[str]
    cast_members: list[str]
    directors: list[str]

    model_config = ConfigDict(from_attributes=True)


class CatalogTitlePage(BaseModel):
    """Represent a paginated catalog discovery response."""

    items: list[CatalogTitle]
    total: int
