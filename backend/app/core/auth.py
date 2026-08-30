"""Validate the configured demo bearer token for protected playback."""

from dataclasses import dataclass
from uuid import UUID

from fastapi import Header, HTTPException, status

from app.core.config import settings


@dataclass(frozen=True)
class DemoIdentity:
    """Represent the typed account identity associated with the demo token."""

    account_id: UUID


async def get_demo_identity(authorization: str | None = Header(default=None)) -> DemoIdentity:
    """Validate the configured bearer token and return the mapped demo identity.

    Args:
        authorization: Raw Authorization request header.

    Returns:
        Authenticated demo account identity.

    Raises:
        HTTPException: If the bearer scheme or configured token is absent or invalid.
    """
    expected = f"Bearer {settings.demo_access_token}"
    if authorization != expected:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or missing bearer token.")
    return DemoIdentity(account_id=UUID(settings.demo_account_id))
