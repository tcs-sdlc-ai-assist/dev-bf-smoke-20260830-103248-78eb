"""Apply playback initialization entitlement and signing rules."""

import hashlib
import hmac
from urllib.parse import urlencode
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.models.account import Profile, Subscription, SubscriptionStatus
from app.models.catalog import ContentType, Title
from app.schemas.playback import (
    CreditsMarker,
    IntroMarkers,
    PlaybackHeartbeatRequest,
    PlaybackHeartbeatResponse,
    PlaybackInitializeRequest,
    PlaybackInitializeResponse,
)
from app.services.resume_store import ResumeStore
from app.services.session_store import ConcurrentStreamsExceededError, SessionStore


class PlaybackDomainError(Exception):
    """Represent a domain validation failure with an HTTP-safe payload."""

    def __init__(self, error: str, message: str, status_code: int) -> None:
        """Initialize a structured domain failure.

        Args:
            error: Stable machine-readable error code.
            message: User-visible failure explanation.
            status_code: HTTP status for the failure.
        """
        super().__init__(message)
        self.error = error
        self.message = message
        self.status_code = status_code


class PlaybackService:
    """Initialize authorized playback sessions for published catalog content."""

    def __init__(self, session: AsyncSession, session_store: SessionStore, resume_store: ResumeStore, config: Settings) -> None:
        """Initialize the service with persistence, volatile stores, and settings.

        Args:
            session: Request-scoped database session.
            session_store: Active session concurrency store.
            resume_store: Profile-specific resume offset store.
            config: Runtime playback configuration.
        """
        self._session = session
        self._session_store = session_store
        self._resume_store = resume_store
        self._config = config

    async def initialize(self, account_id: UUID, request: PlaybackInitializeRequest) -> PlaybackInitializeResponse:
        """Validate entitlement and issue playback context.

        Args:
            account_id: Authenticated account identifier.
            request: Client playback initialization request.

        Returns:
            Signed playback context and marker metadata.

        Raises:
            PlaybackDomainError: If ownership, entitlement, content, or maturity checks fail.
            ConcurrentStreamsExceededError: If no stream capacity remains.
        """
        profile = await self._session.scalar(select(Profile).where(Profile.profile_id == request.profile_id, Profile.account_id == account_id))
        if profile is None:
            raise PlaybackDomainError("PROFILE_NOT_FOUND", "Profile is not available for this account.", 403)
        subscription = await self._session.scalar(
            select(Subscription).where(Subscription.account_id == account_id, Subscription.status == SubscriptionStatus.ACTIVE)
        )
        if subscription is None:
            raise PlaybackDomainError("SUBSCRIPTION_INACTIVE", "An active subscription is required for playback.", 403)
        title = await self._session.scalar(select(Title).where(Title.title_id == request.content_id, Title.is_published.is_(True)))
        if title is None:
            raise PlaybackDomainError("CONTENT_UNAVAILABLE", "Title is not available for playback.", 404)
        if not self._is_maturity_allowed(profile.maturity_rating_ceiling, title.maturity_rating):
            raise PlaybackDomainError("MATURITY_RESTRICTED", "Profile PIN required for TV-MA content.", 403)
        session_id = await self._session_store.create(
            account_id,
            subscription.max_concurrent_streams,
            profile.profile_id,
            title.title_id,
        )
        resume_offset = await self._resume_store.get_offset(account_id, profile.profile_id, title.title_id)
        intro_markers = IntroMarkers(skip_available=title.content_type == ContentType.SERIES, start_sec=120 if title.content_type == ContentType.SERIES else None, end_sec=195 if title.content_type == ContentType.SERIES else None)
        return PlaybackInitializeResponse(
            session_id=session_id,
            playback_manifest_url=self._manifest_url(title.title_id, session_id),
            drm_license_server_url=self._drm_url(request.device_info.drm_system),
            resume_offset_sec=resume_offset,
            intro_markers=intro_markers,
            credits_marker=CreditsMarker(start_sec=3120),
            heartbeat_interval_sec=5,
        )

    async def heartbeat(
        self, account_id: UUID, request: PlaybackHeartbeatRequest
    ) -> PlaybackHeartbeatResponse:
        """Refresh a matching session lock and persist the reported resume position.

        Args:
            account_id: Authenticated account identifier.
            request: Session-bound telemetry pulse.

        Returns:
            The LLD acknowledgement response.

        Raises:
            PlaybackDomainError: If the session is missing or does not match its profile/content.
        """
        active = await self._session_store.refresh(request.session_id)
        if active is None:
            raise PlaybackDomainError(
                "SESSION_NOT_FOUND",
                "Playback session was not found or has expired.",
                404,
            )
        if (
            active.account_id != account_id
            or active.profile_id != request.profile_id
            or active.content_id != request.content_id
        ):
            raise PlaybackDomainError(
                "SESSION_MISMATCH",
                "Playback session does not match the requested profile or content.",
                403,
            )
        await self._resume_store.set_offset(
            account_id,
            request.profile_id,
            request.content_id,
            request.current_position_sec,
        )
        return PlaybackHeartbeatResponse()

    def _manifest_url(self, content_id: UUID, session_id: UUID) -> str:
        """Build an opaque signed manifest URL from configured media infrastructure.

        Args:
            content_id: Published title identifier.
            session_id: Newly issued session identifier.

        Returns:
            Tokenized DASH manifest URL.
        """
        payload = f"{content_id}:{session_id}".encode()
        token = hmac.new(self._config.manifest_signing_secret.encode(), payload, hashlib.sha256).hexdigest()
        return f"{self._config.manifest_base_url.rstrip('/')}/manifests/{content_id}/master.mpd?{urlencode({'token': token})}"

    def _drm_url(self, drm_system: str) -> str:
        """Select a DRM license endpoint from the supplied DRM system.

        Args:
            drm_system: Client DRM system identifier.

        Returns:
            Configured license server endpoint for the normalized DRM system.
        """
        return f"{self._config.drm_license_server_base_url.rstrip('/')}/v1/{drm_system.lower()}/license"

    @staticmethod
    def _is_maturity_allowed(ceiling: str, rating: str) -> bool:
        """Determine whether a profile ceiling permits a content rating.

        Args:
            ceiling: Profile's highest permitted maturity rating.
            rating: Selected title maturity rating.

        Returns:
            Whether the title can start without a PIN challenge.
        """
        ranks = {"TV-Y": 0, "TV-G": 1, "G": 1, "TV-PG": 2, "PG": 2, "TV-14": 3, "PG-13": 3, "TV-MA": 4, "R": 4, "NC-17": 5}
        return ranks.get(rating, 5) <= ranks.get(ceiling, -1)
