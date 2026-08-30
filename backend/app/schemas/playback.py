"""Define request and response schemas for playback initialization."""

from uuid import UUID

from pydantic import BaseModel, Field


class DeviceInfo(BaseModel):
    """Describe client playback and DRM capabilities."""

    device_id: str = Field(min_length=1, max_length=255)
    device_type: str = Field(min_length=1, max_length=64)
    drm_system: str = Field(min_length=1, max_length=64)
    max_supported_resolution: str = Field(min_length=1, max_length=16)
    supports_hdr10: bool


class PlaybackInitializeRequest(BaseModel):
    """Represent a request to start a playback session."""

    profile_id: UUID
    content_id: UUID
    device_info: DeviceInfo


class IntroMarkers(BaseModel):
    """Represent the optional series-intro skip range."""

    skip_available: bool
    start_sec: int | None
    end_sec: int | None


class CreditsMarker(BaseModel):
    """Represent the start of credits for the selected content."""

    start_sec: int


class PlaybackInitializeResponse(BaseModel):
    """Represent signed playback context returned after entitlement checks."""

    session_id: UUID
    playback_manifest_url: str
    drm_license_server_url: str
    resume_offset_sec: int
    intro_markers: IntroMarkers
    credits_marker: CreditsMarker
    heartbeat_interval_sec: int = 5


class PlaybackHeartbeatRequest(BaseModel):
    """Represent a telemetry pulse for an already initialized session."""

    session_id: UUID
    profile_id: UUID
    content_id: UUID
    current_position_sec: int = Field(ge=0)
    buffered_duration_sec: float = Field(ge=0)
    current_bitrate_kbps: int = Field(ge=0)
    dropped_frames_delta: int = Field(ge=0)
    rebuffer_events_delta: int = Field(ge=0)


class PlaybackHeartbeatResponse(BaseModel):
    """Represent the acknowledgement for an accepted telemetry pulse."""

    status: str = "ACK"
    terminate_stream: bool = False
