"""Test catalog-to-playback heartbeat integration against the configured database."""

from uuid import UUID, uuid4

from httpx import AsyncClient

from app.core.config import settings
from app.routers.playback import resume_store, session_store
from tests.test_playback_initialize_api import _headers, _seed_demo_entitlement


async def test_catalog_initialize_heartbeat_then_initialize_returns_resume_offset(client: AsyncClient, seeded_session) -> None:
    """Ensure catalog seed data flows through a session into one scoped resume state.

    Args:
        client: In-process authenticated API client.
        seeded_session: Temporary database session with the catalog seed data.
    """
    await session_store.clear()
    await resume_store.clear()
    await _seed_demo_entitlement(seeded_session)
    catalog = await client.get("/api/v1/catalog/titles?limit=12&offset=0")
    assert catalog.status_code == 200
    content_id = catalog.json()["items"][0]["title_id"]
    initialize_request = {
        "profile_id": settings.demo_adult_profile_id,
        "content_id": content_id,
        "device_info": {"device_id": "integration-web", "device_type": "WEB", "drm_system": "WIDEVINE", "max_supported_resolution": "1080p", "supports_hdr10": False},
    }
    initialized = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=initialize_request)
    assert initialized.status_code == 200
    account_id = UUID(settings.demo_account_id)
    profile_id = UUID(settings.demo_adult_profile_id)
    resolved_content_id = UUID(content_id)
    assert await session_store.active_count(account_id) == 1
    heartbeat = await client.post("/api/v1/playback/session/heartbeat", headers=_headers(), json={
        "session_id": initialized.json()["session_id"], "profile_id": initialize_request["profile_id"], "content_id": content_id,
        "current_position_sec": 133, "buffered_duration_sec": 4.25, "current_bitrate_kbps": 3000,
        "dropped_frames_delta": 1, "rebuffer_events_delta": 0,
    })
    assert heartbeat.json() == {"status": "ACK", "terminate_stream": False}
    assert await resume_store.get_offset(account_id, profile_id, resolved_content_id) == 133
    await session_store.clear()
    assert await session_store.active_count(account_id) == 0
    resumed = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=initialize_request)
    assert resumed.status_code == 200
    assert resumed.json()["resume_offset_sec"] == 133


async def test_catalog_unavailable_content_stops_downstream_session_and_resume_writes(client: AsyncClient, seeded_session) -> None:
    """Ensure a catalog-to-playback failure leaves shared session and resume state empty.

    Args:
        client: In-process authenticated API client.
        seeded_session: Temporary database session with catalog data.
    """
    await session_store.clear()
    await resume_store.clear()
    await _seed_demo_entitlement(seeded_session)
    catalog = await client.get("/api/v1/catalog/titles?limit=12&offset=0")
    assert catalog.status_code == 200
    assert catalog.json()["total"] > 0
    unavailable_request = {
        "profile_id": settings.demo_adult_profile_id,
        "content_id": str(uuid4()),
        "device_info": {"device_id": "integration-web", "device_type": "WEB", "drm_system": "WIDEVINE", "max_supported_resolution": "1080p", "supports_hdr10": False},
    }
    response = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=unavailable_request)
    assert response.status_code == 404
    assert response.json()["error"] == "CONTENT_UNAVAILABLE"
    account_id = UUID(settings.demo_account_id)
    assert await session_store.active_count(account_id) == 0
    assert await resume_store.get_offset(account_id, UUID(settings.demo_adult_profile_id), UUID(unavailable_request["content_id"])) == 0
