"""Provide an async-safe in-memory active playback session store."""

import asyncio
import time
from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass(frozen=True)
class ActiveSession:
    """Represent one active account playback session."""

    session_id: UUID
    account_id: UUID
    expires_at: float


class ConcurrentStreamsExceededError(Exception):
    """Signal that an account has reached its active stream allowance."""


class SessionStore:
    """Track TTL-bound active sessions with atomic per-process admission."""

    def __init__(self, ttl_seconds: int = 15) -> None:
        """Initialize an empty session store.

        Args:
            ttl_seconds: Lifetime applied to newly admitted sessions.
        """
        self._ttl_seconds = ttl_seconds
        self._sessions: dict[UUID, ActiveSession] = {}
        self._lock = asyncio.Lock()

    async def create(self, account_id: UUID, max_concurrent_streams: int) -> UUID:
        """Atomically admit and persist a session when capacity remains.

        Args:
            account_id: Account requesting playback.
            max_concurrent_streams: Maximum simultaneous sessions allowed.

        Returns:
            Newly issued session identifier.

        Raises:
            ConcurrentStreamsExceededError: If active sessions meet the allowance.
        """
        async with self._lock:
            self._purge_expired()
            active_count = sum(session.account_id == account_id for session in self._sessions.values())
            if active_count >= max_concurrent_streams:
                raise ConcurrentStreamsExceededError()
            session_id = uuid4()
            self._sessions[session_id] = ActiveSession(session_id, account_id, time.monotonic() + self._ttl_seconds)
            return session_id

    async def active_count(self, account_id: UUID) -> int:
        """Return non-expired active session count for an account.

        Args:
            account_id: Account whose sessions are counted.

        Returns:
            Number of live sessions.
        """
        async with self._lock:
            self._purge_expired()
            return sum(session.account_id == account_id for session in self._sessions.values())

    async def clear(self) -> None:
        """Remove all active sessions for test or process-reset use."""
        async with self._lock:
            self._sessions.clear()

    def _purge_expired(self) -> None:
        """Remove sessions whose TTL elapsed while holding the store lock."""
        now = time.monotonic()
        expired_ids = [session_id for session_id, session in self._sessions.items() if session.expires_at <= now]
        for session_id in expired_ids:
            del self._sessions[session_id]
