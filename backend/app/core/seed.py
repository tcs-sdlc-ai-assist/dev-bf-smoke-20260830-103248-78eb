"""Seed credible development catalog data idempotently."""

import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.catalog import ContentType, Title

logger = logging.getLogger(__name__)


async def seed_database(session: AsyncSession) -> None:
    """Insert sample titles once while preserving existing catalog records.

    Args:
        session: Session used to seed development data.
    """
    try:
        existing = await session.scalar(select(Title.title_id).limit(1))
        if existing:
            return
        session.add_all([
            Title(content_type=ContentType.MOVIE, name="Tide Country", synopsis="A marine cartographer returns to a storm-worn island to map a vanishing coastline and confront a family secret.", release_year=2024, maturity_rating="PG-13", poster_portrait_url="https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=720&q=85", poster_landscape_url="https://images.unsplash.com/photo-1500534623283-312aade485b7?auto=format&fit=crop&w=1400&q=85", trailer_manifest_url="https://example.com/tide-country/master.m3u8", genres=["Drama", "Adventure"], cast_members=["Mara Iqbal", "Theo Vance"], directors=["Elena Price"], is_published=True),
            Title(content_type=ContentType.SERIES, name="The Quiet Signal", synopsis="An observatory team intercepts a pattern in the night sky that changes the lives of everyone who hears it.", release_year=2023, maturity_rating="TV-14", poster_portrait_url="https://images.unsplash.com/photo-1462331940025-496dfbfc7564?auto=format&fit=crop&w=720&q=85", poster_landscape_url="https://images.unsplash.com/photo-1444703686981-a3abbc4d4fe3?auto=format&fit=crop&w=1400&q=85", trailer_manifest_url="https://example.com/quiet-signal/master.m3u8", genres=["Science Fiction", "Mystery"], cast_members=["Iris Chen", "David Osei"], directors=["Nolan Reeves"], is_published=True),
            Title(content_type=ContentType.MOVIE, name="Cinder & Salt", synopsis="Two rival chefs chase a once-in-a-generation opening in a coastal city where every meal carries a history.", release_year=2024, maturity_rating="R", poster_portrait_url="https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=720&q=85", poster_landscape_url="https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=1400&q=85", trailer_manifest_url="https://example.com/cinder-salt/master.m3u8", genres=["Drama", "Food"], cast_members=["Ayo Mensah", "Sofia Marin"], directors=["Priya Nair"], is_published=True),
            Title(content_type=ContentType.SERIES, name="Northbound", synopsis="A reluctant guide leads strangers across a remote winter route after the last train out is canceled.", release_year=2022, maturity_rating="TV-MA", poster_portrait_url="https://images.unsplash.com/photo-1483347756197-71ef80e95f73?auto=format&fit=crop&w=720&q=85", poster_landscape_url="https://images.unsplash.com/photo-1519681393784-d120267933ba?auto=format&fit=crop&w=1400&q=85", trailer_manifest_url="https://example.com/northbound/master.m3u8", genres=["Thriller", "Drama"], cast_members=["Ruth Bell", "Jonas Hale"], directors=["Mikkel Strand"], is_published=True),
            Title(content_type=ContentType.MOVIE, name="Archive 19", synopsis="An unreleased restoration project awaiting editorial approval.", release_year=2025, maturity_rating="PG", poster_portrait_url="https://images.unsplash.com/photo-1481627834876-b7833e8f5570?auto=format&fit=crop&w=720&q=85", poster_landscape_url="https://images.unsplash.com/photo-1519682337058-a94d519337bc?auto=format&fit=crop&w=1400&q=85", trailer_manifest_url=None, genres=["Documentary"], cast_members=["Lena Ortiz"], directors=["Lena Ortiz"], is_published=False),
        ])
        await session.commit()
    except (OSError, ValueError) as exc:
        await session.rollback()
        logger.warning("Catalog seed skipped: %s", exc)
