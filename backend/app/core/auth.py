"""Reserve authentication boundaries for later protected features."""

from fastapi import HTTPException, status


def playback_not_available() -> None:
    """Reject playback access until the playback feature is implemented.

    Raises:
        HTTPException: Always, with a feature-unavailable response.
    """
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Playback is not available.")
