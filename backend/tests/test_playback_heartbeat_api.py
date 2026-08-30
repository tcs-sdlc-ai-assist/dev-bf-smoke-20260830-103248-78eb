"""Test the protected playback heartbeat HTTP contract."""

from uuid import UUID, uuid4

from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.catalog import Title
from app.routers.playback import resume_store, session_store
from tests.test_playback_initialize_api import _headers, _payload, _seed_demo_entitlement


async def _initialize(client: AsyncClient, session: AsyncSession) -> tuple[dict[str, object], dict[str, object]]:
    """Initialize a clean playback session and return its request and response payloads.

    Args:
        client: In-process authenticated API client.
        session: Temporary database session containing catalog records.

    Returns:
        Initialization request payload and successful response body.
    """
    payload = await _payload(session)
    response = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=payload)
    assert response.status_code == 200
    return payload, response.json()


async def test_heartbeat_returns_exact_ack_and_validates_position(client: AsyncClient, seeded_session: AsyncSession) -> None:
    """Ensure active-session telemetry returns the exact acknowledgement contract.

    Args:
        client: In-process authenticated API client.
        seeded_session: Temporary database session containing catalog data.
    """
    await session_store.clear()
    await resume_store.clear()
    await _seed_demo_entitlement(seeded_session)
    initialize_payload, initialized = await _initialize(client, seeded_session)
    heartbeat = {
        "session_id": initialized["session_id"],
        "profile_id": initialize_payload["profile_id"],
        "content_id": initialize_payload["content_id"],
        "current_position_sec": 87,
        "buffered_duration_sec": 5.5,
        "current_bitrate_kbps": 2400,
        "dropped_frames_delta": 0,
        "rebuffer_events_delta": 0,
    }
    response = await client.post("/api/v1/playback/session/heartbeat", headers=_headers(), json=heartbeat)
    assert response.status_code == 200
    assert response.json() == {"status": "ACK", "terminate_stream": False}
    heartbeat["current_position_sec"] = -1
    invalid = await client.post("/api/v1/playback/session/heartbeat", headers=_headers(), json=heartbeat)
    assert invalid.status_code == 422


async def test_heartbeat_returns_structured_404_for_unknown_session(client: AsyncClient, seeded_session: AsyncSession) -> None:
    """Ensure an unknown heartbeat session does not create session state.

    Args:
        client: In-process authenticated API client.
        seeded_session: Temporary database session containing catalog data.
    """
    await session_store.clear()
    await resume_store.clear()
    await _seed_demo_entitlement(seeded_session)
    payload = await _payload(seeded_session)
    response = await client.post("/api/v1/playback/session/heartbeat", headers=_headers(), json={
        "session_id": str(uuid4()), "profile_id": payload["profile_id"], "content_id": payload["content_id"],
        "current_position_sec": 10, "buffered_duration_sec": 2.0, "current_bitrate_kbps": 1000,
        "dropped_frames_delta": 0, "rebuffer_events_delta": 0,
    })
    assert response.status_code == 404
    assert response.json() == {"error": "SESSION_NOT_FOUND", "message": "Playback session was not found or has expired."}
    assert await session_store.active_count(uuid4()) == 0


async def test_heartbeat_rejects_session_content_mismatch(client: AsyncClient, seeded_session: AsyncSession) -> None:
    """Ensure a session cannot be replayed against another published title.

    Args:
        client: In-process authenticated API client.
        seeded_session: Temporary database session containing catalog data.
    """
    await session_store.clear()
    await resume_store.clear()
    await _seed_demo_entitlement(seeded_session)
    initialize_payload, initialized = await _initialize(client, seeded_session)
    other_title = await seeded_session.scalar(
        select(Title).where(
            Title.title_id != UUID(str(initialize_payload["content_id"])),
            Title.is_published.is_(True),
        )
    )
    assert other_title is not None
    response = await client.post("/api/v1/playback/session/heartbeat", headers=_headers(), json={
        "session_id": initialized["session_id"], "profile_id": initialize_payload["profile_id"], "content_id": str(other_title.title_id),
        "current_position_sec": 10, "buffered_duration_sec": 2.0, "current_bitrate_kbps": 1000,
        "dropped_frames_delta": 0, "rebuffer_events_delta": 0,
    })
    assert response.status_code == 403
    assert response.json() == {"error": "SESSION_MISMATCH", "message": "Playback session does not match the requested profile or content."}
