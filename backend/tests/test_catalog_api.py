"""Test the public catalog HTTP contract."""

from httpx import AsyncClient


async def test_health_is_database_independent(client: AsyncClient) -> None:
    """Ensure liveness stays available without a catalog query."""
    response = await client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


async def test_catalog_lists_only_published_titles_with_pagination(client: AsyncClient) -> None:
    """Ensure list responses use the documented page wrapper and visibility rule."""
    response = await client.get("/api/v1/catalog/titles?limit=1&offset=1")
    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 2
    assert len(body["items"]) == 1
    assert body["items"][0]["name"] == "Brass Sky"


async def test_catalog_rejects_invalid_pagination_bounds(client: AsyncClient) -> None:
    """Ensure page parameters enforce their documented constraints."""
    assert (await client.get("/api/v1/catalog/titles?limit=0")).status_code == 422
    assert (await client.get("/api/v1/catalog/titles?limit=51")).status_code == 422
    assert (await client.get("/api/v1/catalog/titles?offset=-1")).status_code == 422


async def test_catalog_returns_404_for_missing_title(client: AsyncClient) -> None:
    """Ensure unavailable resources use an explicit not-found response."""
    response = await client.get("/api/v1/catalog/titles/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404
    assert response.json()["detail"] == "Title not found."
