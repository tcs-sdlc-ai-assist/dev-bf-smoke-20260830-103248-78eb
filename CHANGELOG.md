# Changelog

## Brownfield revision — 2026-08-30

### Fixed
- Added the missing nginx `/api/` reverse-proxy location in `frontend/nginx.conf`. Requests from the React application to `/api/...` now reach the existing FastAPI backend service on port 8000 instead of falling through to the SPA history fallback.
- Forwarded standard host and client IP headers to the backend through nginx.

### Added
- Brownfield delivery documentation and verification metadata for the existing FastAPI, React/Vite, and PostgreSQL application.

### Compatibility and migration notes
- No database migration or API contract change is required.
- Existing catalog and playback endpoint paths remain unchanged; the proxy fix makes them available through the Docker Compose frontend at the expected same-origin `/api/` path.
