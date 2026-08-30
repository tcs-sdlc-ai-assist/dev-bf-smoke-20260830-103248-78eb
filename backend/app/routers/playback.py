"""Serve protected playback session initialization."""

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.auth import DemoIdentity, get_demo_identity
from app.core.config import settings
from app.core.database import get_session
from app.schemas.playback import (
    PlaybackHeartbeatRequest,
    PlaybackHeartbeatResponse,
    PlaybackInitializeRequest,
    PlaybackInitializeResponse,
)
from app.services.playback_service import PlaybackDomainError, PlaybackService
from app.services.resume_store import ResumeStore
from app.services.session_store import ConcurrentStreamsExceededError, SessionStore

router = APIRouter(prefix="/api/v1/playback", tags=["playback"])
session_store = SessionStore(ttl_seconds=settings.session_ttl_seconds)
resume_store = ResumeStore()


def get_playback_service(session: Annotated[AsyncSession, Depends(get_session)]) -> PlaybackService:
    """Build a request-scoped playback service.

    Args:
        session: Request database session.

    Returns:
        Playback service using shared volatile session state.
    """
    return PlaybackService(session, session_store, resume_store, settings)


@router.post("/session/initialize", response_model=PlaybackInitializeResponse, summary="Initialize a playback session")
async def initialize_session(
    request: PlaybackInitializeRequest,
    identity: Annotated[DemoIdentity, Depends(get_demo_identity)],
    service: Annotated[PlaybackService, Depends(get_playback_service)],
) -> PlaybackInitializeResponse | JSONResponse:
    """Issue playback context after protected entitlement validation.

    Args:
        request: Requested profile, content, and device capabilities.
        identity: Authenticated demo account identity.
        service: Playback application service.

    Returns:
        Playback context or documented structured error response.
    """
    try:
        return await service.initialize(identity.account_id, request)
    except ConcurrentStreamsExceededError:
        return JSONResponse(status_code=403, content={"error": "CONCURRENT_STREAMS_EXCEEDED", "message": "Account has reached maximum active streams (2). Stop playback on another device to continue."})
    except PlaybackDomainError as error:
        return JSONResponse(status_code=error.status_code, content={"error": error.error, "message": error.message})


@router.post(
    "/session/heartbeat",
    response_model=PlaybackHeartbeatResponse,
    summary="Record a playback heartbeat",
)
async def heartbeat_session(
    request: PlaybackHeartbeatRequest,
    identity: Annotated[DemoIdentity, Depends(get_demo_identity)],
    service: Annotated[PlaybackService, Depends(get_playback_service)],
) -> PlaybackHeartbeatResponse | JSONResponse:
    """Refresh a session lock and save the reported playback position.

    Args:
        request: Session-bound telemetry data from the player.
        identity: Authenticated demo account identity.
        service: Playback application service.

    Returns:
        The LLD acknowledgement or a structured session error.
    """
    try:
        return await service.heartbeat(identity.account_id, request)
    except PlaybackDomainError as error:
        return JSONResponse(
            status_code=error.status_code,
            content={"error": error.error, "message": error.message},
        )
