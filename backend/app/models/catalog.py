"""Define SQLAlchemy models for published streaming catalog metadata."""

import enum
import uuid

from sqlalchemy import Boolean, Enum, Integer, String, Text
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import JSON

from app.core.database import Base


class ContentType(str, enum.Enum):
    """Enumerate catalog title kinds."""

    MOVIE = "MOVIE"
    SERIES = "SERIES"


class Title(Base):
    """Persist one movie or series available to catalog discovery."""

    __tablename__ = "titles"

    title_id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    content_type: Mapped[ContentType] = mapped_column(Enum(ContentType), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    synopsis: Mapped[str] = mapped_column(Text, nullable=False)
    release_year: Mapped[int] = mapped_column(Integer, nullable=False)
    maturity_rating: Mapped[str] = mapped_column(String(16), nullable=False)
    poster_portrait_url: Mapped[str] = mapped_column(Text, nullable=False)
    poster_landscape_url: Mapped[str] = mapped_column(Text, nullable=False)
    trailer_manifest_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    genres: Mapped[list[str]] = mapped_column(JSON().with_variant(ARRAY(Text), "postgresql"), nullable=False)
    cast_members: Mapped[list[str]] = mapped_column(JSON().with_variant(ARRAY(Text), "postgresql"), nullable=False)
    directors: Mapped[list[str]] = mapped_column(JSON().with_variant(ARRAY(Text), "postgresql"), nullable=False)
    is_published: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False, index=True)
