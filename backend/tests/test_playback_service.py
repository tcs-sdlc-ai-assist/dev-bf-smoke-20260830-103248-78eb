"""Test playback initialization domain rules against temporary SQLite."""

import datetime
from uuid import UUID

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.models.account import Account, Profile, Subscription, SubscriptionStatus, SubscriptionTier
from app.models.catalog import ContentType, Title
from app.schemas.playback import DeviceInfo, PlaybackInitializeRequest
from app.services.playback_service import PlaybackDomainError, PlaybackService
from app.services.resume_store import ResumeStore
from app.services.session_store import ConcurrentStreamsExceededError, SessionStore


async def _add_entitlement(session: AsyncSession, ceiling: str = "TV-MA") -> tuple[UUID, UUID]:
    """Add an active account subscription and profile for playback tests.

    Args:
        session: Temporary test database session.
        ceiling: Profile maturity ceiling to persist.

    Returns:
        Account and profile identifiers.
    """
    account = Account(email=f"{ceiling.lower()}@example.com", password_hash="test")
    account.subscriptions.append(Subscription(tier=SubscriptionTier.STANDARD, status=SubscriptionStatus.ACTIVE, current_period_start=datetime.datetime.now(datetime.UTC), current_period_end=datetime.datetime.now(datetime.UTC) + datetime.timedelta(days=1), max_concurrent_streams=2, max_resolution="1080p"))
    account.profiles.append(Profile(profile_name="Viewer", avatar_url="https://example.com/avatar.png", maturity_rating_ceiling=ceiling))
    session.add(account)
    await session.commit()
    return account.account_id, account.profiles[0].profile_id


def _request(profile_id: UUID, content_id: UUID) -> PlaybackInitializeRequest:
    """Build a valid playback initialization request.

    Args:
        profile_id: Profile requesting playback.
        content_id: Published content selected for playback.

    Returns:
        Valid initialization request.
    """
    return PlaybackInitializeRequest(profile_id=profile_id, content_id=content_id, device_info=DeviceInfo(device_id="test-device", device_type="WEB", drm_system="WIDEVINE", max_supported_resolution="1080p", supports_hdr10=False))


async def test_initialize_starts_persisted_active_session(seeded_session: AsyncSession) -> None:
    """Ensure an entitled adult profile receives signed playback context and active state."""
    account_id, profile_id = await _add_entitlement(seeded_session)
    title = await seeded_session.scalar(__import__("sqlalchemy").select(Title).where(Title.content_type == ContentType.SERIES))
    assert title is not None
    store = SessionStore()
    result = await PlaybackService(seeded_session, store, ResumeStore(), Settings(manifest_base_url="https://media.test", drm_license_server_base_url="https://drm.test")).initialize(account_id, _request(profile_id, title.title_id))
    assert result.resume_offset_sec == 0
    assert result.intro_markers.skip_available is True
    assert result.playback_manifest_url.startswith("https://media.test/")
    assert result.drm_license_server_url == "https://drm.test/v1/widevine/license"
    assert await store.active_count(account_id) == 1


async def test_initialize_rejects_maturity_above_profile_ceiling(seeded_session: AsyncSession) -> None:
    """Ensure a PG profile cannot initialize TV-MA playback."""
    account_id, profile_id = await _add_entitlement(seeded_session, ceiling="PG")
    title = Title(content_type=ContentType.MOVIE, name="Restricted", synopsis="Restricted.", release_year=2024, maturity_rating="TV-MA", poster_portrait_url="https://example.com/p.jpg", poster_landscape_url="https://example.com/l.jpg", trailer_manifest_url=None, genres=["Drama"], cast_members=["A"], directors=["D"], is_published=True)
    seeded_session.add(title)
    await seeded_session.commit()
    with pytest.raises(PlaybackDomainError, match="Profile PIN required") as captured:
        await PlaybackService(seeded_session, SessionStore(), ResumeStore(), Settings()).initialize(account_id, _request(profile_id, title.title_id))
    assert captured.value.error == "MATURITY_RESTRICTED"


async def test_initialize_rejects_when_stream_allowance_is_full(seeded_session: AsyncSession) -> None:
    """Ensure a third concurrent start is rejected for the STANDARD allowance."""
    account_id, profile_id = await _add_entitlement(seeded_session)
    title = await seeded_session.scalar(__import__("sqlalchemy").select(Title).where(Title.content_type == ContentType.MOVIE))
    assert title is not None
    service = PlaybackService(seeded_session, SessionStore(), ResumeStore(), Settings())
    await service.initialize(account_id, _request(profile_id, title.title_id))
    await service.initialize(account_id, _request(profile_id, title.title_id))
    with pytest.raises(ConcurrentStreamsExceededError):
        await service.initialize(account_id, _request(profile_id, title.title_id))
