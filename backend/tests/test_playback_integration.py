"""Test catalog-to-playback heartbeat integration against SQLite."""

from httpx import AsyncClient

from app.routers.playback import resume_store, session_store
from tests.test_playback_initialize_api import _headers, _seed_demo_entitlement


async def test_catalog_initialize_heartbeat_then_initialize_returns_resume_offset(client: AsyncClient, seeded_session) -> None:
    """Ensure catalog seed data flows through a session into saved resume state.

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
        "profile_id": "22222222-2222-2222-2222-222222222222",
        "content_id": content_id,
        "device_info": {"device_id": "integration-web", "device_type": "WEB", "drm_system": "WIDEVINE", "max_supported_resolution": "1080p", "supports_hdr10": False},
    }
    initialized = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=initialize_request)
    assert initialized.status_code == 200
    heartbeat = await client.post("/api/v1/playback/session/heartbeat", headers=_headers(), json={
        "session_id": initialized.json()["session_id"], "profile_id": initialize_request["profile_id"], "content_id": content_id,
        "current_position_sec": 133, "buffered_duration_sec": 4.25, "current_bitrate_kbps": 3000,
        "dropped_frames_delta": 1, "rebuffer_events_delta": 0,
    })
    assert heartbeat.json() == {"status": "ACK", "terminate_stream": False}
    await session_store.clear()
    resumed = await client.post("/api/v1/playback/session/initialize", headers=_headers(), json=initialize_request)
    assert resumed.status_code == 200
    assert resumed.json()["resume_offset_sec"] == 133
