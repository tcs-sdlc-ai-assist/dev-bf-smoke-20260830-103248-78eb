"""Provide in-memory account/profile/content resume offsets."""

import asyncio
from uuid import UUID


class ResumeStore:
    """Store resume offsets keyed by account, profile, and content."""

    def __init__(self) -> None:
        """Initialize an empty resume state store."""
        self._offsets: dict[tuple[UUID, UUID, UUID], int] = {}
        self._lock = asyncio.Lock()

    async def get_offset(self, account_id: UUID, profile_id: UUID, content_id: UUID) -> int:
        """Return a saved offset or the required zero-second default.

        Args:
            account_id: Owning account identifier.
            profile_id: Playback profile identifier.
            content_id: Selected content identifier.

        Returns:
            Saved offset in seconds, or zero when absent.
        """
        async with self._lock:
            return self._offsets.get((account_id, profile_id, content_id), 0)

    async def set_offset(self, account_id: UUID, profile_id: UUID, content_id: UUID, offset_sec: int) -> None:
        """Persist a non-negative resume offset.

        Args:
            account_id: Owning account identifier.
            profile_id: Playback profile identifier.
            content_id: Selected content identifier.
            offset_sec: Latest observed playback position.

        Raises:
            ValueError: If an invalid negative offset is supplied.
        """
        if offset_sec < 0:
            raise ValueError("Resume offset must be non-negative.")
        async with self._lock:
            self._offsets[(account_id, profile_id, content_id)] = offset_sec

    async def clear(self) -> None:
        """Remove all saved resume positions for test or process-reset use."""
        async with self._lock:
            self._offsets.clear()
