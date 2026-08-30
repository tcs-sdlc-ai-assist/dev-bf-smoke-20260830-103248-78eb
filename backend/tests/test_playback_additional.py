"""Cover remaining playback service branches and request validation boundaries."""

import datetime
from uuid import UUID, uuid4

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings, settings
from app.models.account import Account, Profile, Subscription, SubscriptionStatus, SubscriptionTier
from app.models.catalog import ContentType, Title
from app.routers.playback import resume_store, session_store
from app.schemas.playback import DeviceInfo, PlaybackHeartbeatRequest, PlaybackInitializeRequest
from app.services.playback_service import PlaybackDomainError, PlaybackService
from app.services.resume_store import ResumeStore
from app.services.session_store import SessionStore
from tests.test_playback_initialize_api import _headers, _payload, _seed_demo_entitlement


def _device() -> DeviceInfo:
    """Build valid device metadata for direct service tests.

    Returns:
        A valid web playback device description.
    """
    return DeviceInfo(
        device_id="branch-device",
        device_type="WEB",
        drm_system="WIDEVINE",
        max_supported_resolution="1080p",
        supports_hdr10=False,
    )


async def _active_account(session: AsyncSession, status: SubscriptionStatus = SubscriptionStatus.ACTIVE) -> tuple[UUID, UUID]:
    """Persist one account with a configurable subscription state.

    Args:
        session: Temporary database session.
        status: Subscription state to attach.

    Returns:
        Account and profile identifiers.
    """
    account = Account(email=f"{uuid4()}@example.com", password_hash="test")
    account.subscriptions.append(
        Subscription(
            tier=SubscriptionTier.STANDARD,
            status=status,
            current_period_start=datetime.datetime.now(datetime.UTC),
            current_period_end=datetime.datetime.now(datetime.UTC) + datetime.timedelta(days=1),
            max_concurrent_streams=2,
            max_resolution="1080p",
        )
    )
    account.profiles.append(Profile(profile_name="Branch Viewer", avatar_url="https://example.com/a.png"))
    session.add(account)
    await session.commit()
    return account.account_id, account.profiles[0].profile_id


async def test_service_rejects_foreign_profile_inactive_subscription_and_missing_content(seeded_session: AsyncSession) -> None:
    """Ensure distinct entitlement failures are explicit and fail before session creation."""
    account_id, profile_id = await _active_account(seeded_session)
    inactive_account_id, inactive_profile_id = await _active_account(seeded_session, SubscriptionStatus.CANCELED)
    title = await seeded_session.scalar(select(Title).where(Title.is_published.is_(True)))
    assert title is not None
    service = PlaybackService(seeded_session, SessionStore(), ResumeStore(), Settings())
    with pytest.raises(PlaybackDomainError) as foreign_profile:
        await service.initialize(account_id, PlaybackInitializeRequest(profile_id=inactive_profile_id, content_id=title.title_id, device_info=_device()))
    assert foreign_profile.value.error == "PROFILE_NOT_FOUND"
    with pytest.raises(PlaybackDomainError) as inactive_subscription:
        await service.initialize(inactive_account_id, PlaybackInitializeRequest(profile_id=inactive_profile_id, content_id=title.title_id, device_info=_device()))
    assert inactive_subscription.value.error == "SUBSCRIPTION_INACTIVE"
    with pytest.raises(PlaybackDomainError) as missing_content:
        await service.initialize(account_id, PlaybackInitializeRequest(profile_id=profile_id, content_id=uuid4(), device_info=_device()))
    assert missing_content.value.error == "CONTENT_UNAVAILABLE"


async def test_service_marks_movies_without_intro_and_rejects_invalid_resume_and_heartbeat(seeded_session: AsyncSession) -> None:
    """Ensure movie markers, volatile session matching, and resume validation are enforced."""
    account_id, profile_id = await _active_account(seeded_session)
    movie = await seeded_session.scalar(select(Title).where(Title.content_type == ContentType.MOVIE, Title.is_published.is_(True)))
    assert movie is not None
    store = SessionStore()
    resume = ResumeStore()
    service = PlaybackService(seeded_session, store, resume, Settings())
    initialized = await service.initialize(account_id, PlaybackInitializeRequest(profile_id=profile_id, content_id=movie.title_id, device_info=_device()))
    assert initialized.intro_markers.skip_available is False
    assert initialized.intro_markers.start_sec is None
    with pytest.raises(ValueError):
        await resume.set_offset(account_id, profile_id, movie.title_id, -1)
    with pytest.raises(PlaybackDomainError) as missing_session:
        await service.heartbeat(account_id, PlaybackHeartbeatRequest(session_id=uuid4(), profile_id=profile_id, content_id=movie.title_id, current_position_sec=1, buffered_duration_sec=1.0, current_bitrate_kbps=100, dropped_frames_delta=0, rebuffer_events_delta=0))
    assert missing_session.value.error == "SESSION_NOT_FOUND"
    with pytest.raises(PlaybackDomainError) as mismatch:
        await service.heartbeat(account_id, PlaybackHeartbeatRequest(session_id=initialized.session_id, profile_id=profile_id, content_id=uuid4(), current_position_sec=1, buffered_duration_sec=1.0, current_bitrate_kbps=100, dropped_frames_delta=0, rebuffer_events_delta=0))
    assert mismatch.value.error == "SESSION_MISMATCH"


async def test_playback_api_rejects_malformed_initialize_and_heartbeat_payloads(client: AsyncClient, seeded_session: AsyncSession) -> None:
    """Ensure required fields, UUIDs, constrained strings, and telemetry values validate at HTTP boundaries."""
    await session_store.clear()
    await resume_store.clear()
    await _seed_demo_entitlement(seeded_session)
    payload = await _payload(seeded_session)
    missing_profile = dict(payload)
    del missing_profile["profile_id"]
    assert (await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=missing_profile)).status_code == 422
    invalid_uuid = dict(payload, profile_id="not-a-uuid")
    assert (await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=invalid_uuid)).status_code == 422
    blank_device = dict(payload, device_info={**payload["device_info"], "device_id": ""})
    assert (await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=blank_device)).status_code == 422
    oversized_device = dict(payload, device_info={**payload["device_info"], "device_id": "x" * 256})
    assert (await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=oversized_device)).status_code == 422
    initialized = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=payload)
    assert initialized.status_code == 200
    heartbeat = {"session_id": initialized.json()["session_id"], "profile_id": payload["profile_id"], "content_id": payload["content_id"], "current_position_sec": 0, "buffered_duration_sec": 0.0, "current_bitrate_kbps": 0, "dropped_frames_delta": 0, "rebuffer_events_delta": 0}
    for field in ("buffered_duration_sec", "current_bitrate_kbps", "dropped_frames_delta", "rebuffer_events_delta"):
        invalid = dict(heartbeat, **{field: -1})
        assert (await client.post("/api/v1/playback/session/heartbeat", headers=_headers(), json=invalid)).status_code == 422
    assert (await client.post("/api/v1/playback/session/heartbeat", json=heartbeat)).status_code == 401
    assert (await client.post("/api/v1/playback/session/heartbeat", headers={"Authorization": "Bearer wrong"}, json=heartbeat)).status_code == 401


async def test_initialize_returns_404_for_missing_or_unpublished_content(client: AsyncClient, seeded_session: AsyncSession) -> None:
    """Ensure unavailable content cannot start a session and returns a stable structured 404."""
    await session_store.clear()
    await _seed_demo_entitlement(seeded_session)
    payload = await _payload(seeded_session)
    for content_id in (str(uuid4()), str((await seeded_session.scalar(select(Title.title_id).where(Title.is_published.is_(False)))))):
        response = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json={**payload, "content_id": content_id})
        assert response.status_code == 404
        assert response.json() == {"error": "CONTENT_UNAVAILABLE", "message": "Title is not available for playback."}


async def test_catalog_rejects_injection_like_input_without_server_error(client: AsyncClient) -> None:
    """Ensure malformed path/query values are safely rejected rather than interpolated into queries."""
    response = await client.get("/api/v1/catalog/titles/%27%20OR%201%3D1--")
    assert response.status_code == 404
    assert (await client.get("/api/v1/catalog/titles?limit=1%20OR%201%3D1")).status_code == 422
