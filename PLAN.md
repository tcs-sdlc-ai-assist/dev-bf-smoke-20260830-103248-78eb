# CloneFlix local playback platform plan

## Outcome
Build a runnable local web application where a viewer browses a seeded streaming catalog, opens a title, initializes the LLD-defined playback session, and sends telemetry heartbeats while viewing session state. The implementation preserves the prescribed `POST /api/v1/playback/session/initialize` and `POST /api/v1/playback/session/heartbeat` contracts and their concurrency/maturity behavior.

## Upstream and assumptions
- Read: `/hld_architect/hld.md`, `/lld_architect/netflix_clone_lld.md`, and `/discovery_next/prd.md` (only to fill the catalog and player UI journey absent from the designs).
- Human-approved local stack: FastAPI + React/Vite TypeScript + PostgreSQL. Redis concurrency locks and Scylla resume state are replaceable, in-memory local adapters. Docker Compose includes PostgreSQL.
- **Inferred local contract:** `GET /api/v1/catalog/titles` and `GET /api/v1/catalog/titles/{title_id}` provide bounded, published catalog reads because no catalog REST path is specified in the LLD. These routes are deliberately isolated from the prescribed playback contract.
- **Inferred dev auth:** a configured demo bearer token maps to the seeded account. It is needed to exercise the LLD’s required bearer-authenticated endpoints because token issuance is out of the defined local scope.

## UI decision
- Mode: new.
- Product shape: consumer streaming catalog and focused playback workflow.
- House style: `design-modern`, selected for a cinematic consumer experience. The palette uses deep blue-green surfaces with amber action color, not generic indigo; the type pairing is Space Grotesk display with Manrope body. Catalog imagery is real seeded remote photography with readable scrims. The homepage has a single feature focal surface and responsive rails; the playback page emphasizes controls and telemetry without a dashboard shell.
- Planned UI states: catalog loading/error/populated, title detail loading/error, playback initialization error (including maturity or concurrency denial), initialized session, and heartbeat acknowledgement.

## API contract
- `GET /api/health` -> `{ "status": "ok" }`.
- `GET /api/v1/catalog/titles?limit=12&offset=0` -> `{ "items": [Title], "total": number }`; `limit` is 1-50 and only published titles appear.
- `GET /api/v1/catalog/titles/{title_id}` -> `Title` or `404`.
- `POST /api/v1/playback/session/initialize` uses the exact LLD request field names and returns the LLD response shape. It returns `403` with the exact documented concurrency/maturity error identifiers when applicable.
- `POST /api/v1/playback/session/heartbeat` uses the exact LLD request and response fields, refreshes the local lock and updates local resume state. Unknown or expired sessions return `404`.

## Files

### Shared application and deployment foundation
- `.gitignore` - excludes local environment, dependency, build, cache, and runtime artifacts.
- `docker-compose.yml` - frontend, backend, and PostgreSQL services with service-name networking.
- `backend/requirements.txt` - pinned Python API, ORM, Postgres, and test dependencies.
- `backend/.env.example` - complete non-secret backend environment contract.
- `backend/Dockerfile` - production FastAPI container image.
- `backend/app/core/config.py` - typed environment configuration.
- `backend/app/core/database.py` - SQLAlchemy engine/session and local development schema setup.
- `backend/app/core/seed.py` - idempotent demo account, profile, subscription, and catalog seed data.
- `backend/app/core/auth.py` - bearer-token dependency for the configured local demo token.
- `backend/app/main.py` - FastAPI lifespan, CORS, health, and route registry.
- `frontend/package.json` - pinned Vite/React, test, and browser test dependencies.
- `frontend/.env.example` - frontend API-base environment contract.
- `frontend/Dockerfile` and `frontend/nginx.conf` - build and history-fallback static serving configuration.
- `frontend/vite.config.ts`, `frontend/tsconfig.json`, `frontend/index.html` - strict Vite build and proxy configuration.
- `frontend/src/main.tsx`, `frontend/src/App.tsx`, `frontend/src/routes.tsx`, `frontend/src/index.css` - application entry, routes, and token-driven global visual layer.
- `frontend/src/types.ts` - shared frontend API/domain types.

### Slice 1: Catalog discovery
- `backend/app/models/catalog.py` - SQLAlchemy title model aligned to the local LLD catalog read scope.
- `backend/app/schemas/catalog.py` - typed catalog read schemas and pagination envelope.
- `backend/app/repositories/catalog_repository.py` - bounded published-title queries.
- `backend/app/services/catalog_service.py` - catalog business rules and mapping.
- `backend/app/routers/catalog.py` - inferred versioned catalog routes.
- `backend/tests/test_catalog_service.py` - service happy/empty behavior tests.
- `backend/tests/test_catalog_api.py` - HTTP pagination, publication filtering, and missing-title tests.
- `frontend/src/api/catalog.ts` - catalog HTTP client.
- `frontend/src/hooks/useCatalog.ts` - loading, error, and populated catalog state.
- `frontend/src/components/catalog/TitleCard.tsx` - accessible catalog card.
- `frontend/src/components/catalog/CatalogRail.tsx` - responsive catalog rail.
- `frontend/src/pages/CatalogPage.tsx` - catalog browsing page and states.
- `frontend/src/pages/CatalogPage.test.tsx` - component workflow test.
- `frontend/e2e/catalog.spec.ts` - post-slice browser catalog journey.

### Slice 2: Playback session initialization
- `backend/app/models/account.py` - account, subscription, and profile models aligned to required LLD fields.
- `backend/app/schemas/playback.py` - exact typed initialize/heartbeat request and response schemas.
- `backend/app/services/session_store.py` - local Redis-like TTL concurrency lock adapter.
- `backend/app/services/resume_store.py` - local Scylla-like resume state adapter.
- `backend/app/services/playback_service.py` - entitlement, maturity, lock, manifest, and session orchestration.
- `backend/app/routers/playback.py` - LLD playback initialization route.
- `backend/tests/test_playback_service.py` - successful, maturity-restricted, and concurrency-exceeded service behavior tests.
- `backend/tests/test_playback_initialize_api.py` - exact HTTP request/response/error-contract tests.
- `frontend/src/api/playback.ts` - initialize and heartbeat HTTP client.
- `frontend/src/hooks/usePlaybackSession.ts` - initialized/loading/error session state.
- `frontend/src/components/playback/PlaybackPanel.tsx` - session initialization controls and response display.
- `frontend/src/pages/PlaybackPage.tsx` - title-specific playback page.
- `frontend/src/pages/PlaybackPage.test.tsx` - UI handling for success and server rejection.
- `frontend/e2e/playback.spec.ts` - post-slice initialization browser flow.

### Slice 3: Telemetry heartbeat and resume integration
- `backend/app/services/playback_service.py` - heartbeat handling, lock refresh, and resume write behavior.
- `backend/app/routers/playback.py` - LLD heartbeat route.
- `backend/tests/test_playback_heartbeat_api.py` - heartbeat acknowledgement and unknown-session HTTP tests.
- `frontend/src/components/playback/HeartbeatControls.tsx` - telemetry form and acknowledgement state.
- `frontend/src/pages/PlaybackPage.tsx` - heartbeat integration into the initialized player state.
- `frontend/src/pages/HeartbeatControls.test.tsx` - heartbeat UI workflow test.
- `frontend/e2e/heartbeat.spec.ts` - post-slice browser heartbeat journey.
- `backend/tests/test_playback_integration.py` - catalog-to-playback resume/concurrency cross-feature integration test.

### Cross-feature verification and delivery
- `frontend/e2e/states.spec.ts` - browser loading, empty-state, and unauthorized UI coverage.
- `frontend/playwright.config.ts` - browser runner and live-server configuration.
- `frontend/vitest.config.ts` - frontend component-test configuration.
- `frontend/src/test-setup.ts` - DOM test setup.
- `README.md` - setup, environment, dev, Docker, and test instructions.
- `test_report.yaml` - executed unit, API, integration, E2E, build, and compose results.
- `developer_metadata.json` - downstream outcome projection written after Git push.
- `publish_manifest.yaml` - deliverable manifest written after Git push.

## Ordered work
1. **Catalog discovery**: establish the deployable foundation and seed catalog, then deliver the inferred bounded catalog read flow through API and responsive catalog UI. This gives playback a valid content selection.
2. **Playback session initialization**: add the LLD-defined initialization contract, subscription/maturity/concurrency rules, and a title-specific session initiation UI.
3. **Telemetry heartbeat and resume integration**: deliver the LLD heartbeat contract and client controls, with local lock refresh and resume update. Test catalog-to-playback data flow after all slices.
4. Write the listed Playwright specs only after all feature slices are committed, then visually review desktop/mobile and run cross-feature tests.

## Verification
- Backend unit/API: `PYTHONPATH=. "$HOME/venvs/cloneflix/bin/python" -m pytest tests -q` from `backend/` -> all service and HTTP tests pass.
- Frontend unit: `node node_modules/vitest/vitest.mjs run` from `frontend/` -> discovered component tests pass.
- Integration: `PYTHONPATH=. "$HOME/venvs/cloneflix/bin/python" -m pytest tests/test_playback_integration.py -q` from `backend/` -> catalog-to-playback state test passes.
- E2E: `node node_modules/@playwright/test/cli.js test` from `frontend/` -> catalog, initialize, and heartbeat journeys pass against live tiers.
- Build: `node node_modules/vite/bin/vite.js build` from `frontend/` -> exits 0 with no type errors.
- Compose: `docker compose up --build -d` from the repository root -> all three services build and start; `/api/health` returns 200 through the frontend proxy.
