"""Test the protected playback initialization HTTP contract."""

import datetime
from uuid import UUID

from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.account import Account, Profile, Subscription, SubscriptionStatus, SubscriptionTier
from app.models.catalog import ContentType, Title
from app.routers.playback import session_store


def _headers() -> dict[str, str]:
    """Build authenticated headers for the configured demo identity.

    Returns:
        Header mapping with the configured bearer token.
    """
    return {"Authorization": f"Bearer {settings.demo_access_token}"}


async def _seed_demo_entitlement(session: AsyncSession, ceiling: str = "TV-MA") -> None:
    """Persist the fixed configured demo account and profile.

    Args:
        session: Temporary test database session.
        ceiling: Demo profile maturity ceiling.
    """
    account = Account(account_id=UUID(settings.demo_account_id), email="demo@lantern.example", password_hash="test")
    account.subscriptions.append(Subscription(tier=SubscriptionTier.STANDARD, status=SubscriptionStatus.ACTIVE, current_period_start=datetime.datetime.now(datetime.UTC), current_period_end=datetime.datetime.now(datetime.UTC) + datetime.timedelta(days=1), max_concurrent_streams=2, max_resolution="1080p"))
    account.profiles.append(Profile(profile_id=UUID(settings.demo_adult_profile_id), profile_name="Adult", avatar_url="https://example.com/adult.jpg", maturity_rating_ceiling=ceiling))
    session.add(account)
    await session.commit()


async def _payload(session: AsyncSession) -> dict[str, object]:
    """Build a valid request body using a published title.

    Args:
        session: Temporary test database session.

    Returns:
        Valid initialization payload.
    """
    title = await session.scalar(select(Title).where(Title.is_published.is_(True), Title.content_type == ContentType.SERIES))
    assert title is not None
    return {"profile_id": settings.demo_adult_profile_id, "content_id": str(title.title_id), "device_info": {"device_id": "web-1", "device_type": "WEB", "drm_system": "WIDEVINE", "max_supported_resolution": "1080p", "supports_hdr10": False}}


async def test_initialize_matches_documented_success_contract(client: AsyncClient, seeded_session: AsyncSession) -> None:
    """Ensure initialization returns exactly the required top-level response fields."""
    await session_store.clear()
    await _seed_demo_entitlement(seeded_session)
    response = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=await _payload(seeded_session))
    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"session_id", "playback_manifest_url", "drm_license_server_url", "resume_offset_sec", "intro_markers", "credits_marker", "heartbeat_interval_sec"}
    assert body["heartbeat_interval_sec"] == 5
    assert body["intro_markers"] == {"skip_available": True, "start_sec": 120, "end_sec": 195}


async def test_initialize_requires_valid_bearer(client: AsyncClient, seeded_session: AsyncSession) -> None:
    """Ensure requests with no bearer token receive 401."""
    response = await client.post("/api/v1/playback/session/initialize", json=await _payload(seeded_session))
    assert response.status_code == 401


async def test_initialize_returns_exact_maturity_error(client: AsyncClient, seeded_session: AsyncSession) -> None:
    """Ensure profile maturity rejection has the LLD's exact 403 body."""
    await session_store.clear()
    await _seed_demo_entitlement(seeded_session, ceiling="PG")
    title = Title(content_type=ContentType.MOVIE, name="TV-MA", synopsis="Restricted.", release_year=2024, maturity_rating="TV-MA", poster_portrait_url="https://example.com/p.jpg", poster_landscape_url="https://example.com/l.jpg", trailer_manifest_url=None, genres=["Drama"], cast_members=["A"], directors=["D"], is_published=True)
    seeded_session.add(title)
    await seeded_session.commit()
    response = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json={"profile_id": settings.demo_adult_profile_id, "content_id": str(title.title_id), "device_info": {"device_id": "web-1", "device_type": "WEB", "drm_system": "WIDEVINE", "max_supported_resolution": "1080p", "supports_hdr10": False}})
    assert response.status_code == 403
    assert response.json() == {"error": "MATURITY_RESTRICTED", "message": "Profile PIN required for TV-MA content."}


async def test_initialize_returns_exact_concurrency_error(client: AsyncClient, seeded_session: AsyncSession) -> None:
    """Ensure a third active initialization uses the exact concurrency error body."""
    await session_store.clear()
    await _seed_demo_entitlement(seeded_session)
    payload = await _payload(seeded_session)
    assert (await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=payload)).status_code == 200
    assert (await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=payload)).status_code == 200
    response = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=payload)
    assert response.status_code == 403
    assert response.json() == {"error": "CONCURRENT_STREAMS_EXCEEDED", "message": "Account has reached maximum active streams (2). Stop playback on another device to continue."}
