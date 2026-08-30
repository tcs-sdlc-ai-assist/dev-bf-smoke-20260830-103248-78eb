# CloneFlix local playback platform

A full-stack local implementation of the Netflix Clone HLD/LLD playback flow. Viewers browse seeded published titles, initialize an entitled playback session, and submit a heartbeat that refreshes stream concurrency state and persists the resume offset.

## Stack

- Backend: Python 3.12+ / FastAPI / SQLAlchemy 2.0
- Frontend: React 18 / TypeScript / Vite
- Database: PostgreSQL 16 in Docker Compose; file-backed SQLite only for local fallback and isolated browser startup
- Verification: pytest, Vitest, Playwright Chromium

## Implemented contracts

- `GET /api/health`
- `GET /api/v1/catalog/titles?limit=&offset=` (local inferred catalog read contract)
- `GET /api/v1/catalog/titles/{title_id}` (local inferred catalog read contract)
- `POST /api/v1/playback/session/initialize` (LLD contract)
- `POST /api/v1/playback/session/heartbeat` (LLD contract)

The protected playback endpoints use the configured demo bearer token. The local adapter uses in-memory TTL session locks and resume state to stand in for the HLD’s Redis and Scylla responsibilities.

## Environment

Copy and adapt the per-tier templates as needed:

```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

Do not commit either `.env` file. `SESSION_TTL_SECONDS` defaults to the LLD’s 15 seconds. Playwright uses a separate temporary one-second-isolation setting only for browser-test cleanup.

## Run locally

### Backend

```bash
cd backend
python3 -m venv --copies "$HOME/venvs/cloneflix"
"$HOME/venvs/cloneflix/bin/pip" install -r requirements.txt
PYTHONPATH=. "$HOME/venvs/cloneflix/bin/python" -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Frontend

```bash
cd frontend
npm install --no-bin-links
node node_modules/vite/bin/vite.js --host 127.0.0.1 --port 5173
```

The Vite development proxy forwards `/api` to `VITE_PROXY_TARGET`; the shipped frontend defaults to same-origin API paths.

### Docker Compose

```bash
docker compose up --build
```

Services are available at frontend `http://localhost:8080` and backend health `http://localhost:8000/api/health`. The frontend nginx service reverse-proxies same-origin `/api/` requests to the backend service, including `http://localhost:8080/api/health`.

## Test commands

```bash
# Backend unit/API suite against a PostgreSQL test database
cd backend
TEST_DATABASE_URL='postgresql+asyncpg://cloneflix:cloneflix@127.0.0.1:55432/cloneflix_test' \
  PYTHONPATH=. "$HOME/venvs/cloneflix/bin/python" -m pytest tests -q

# React component tests
cd frontend
node node_modules/vitest/vitest.mjs run

# Browser provisioning and E2E
node node_modules/@playwright/test/cli.js install chromium
node node_modules/@playwright/test/cli.js test

# Production frontend build
node node_modules/vite/bin/vite.js build
```

`frontend/playwright.config.ts` starts the FastAPI and Vite tiers for E2E, runs one worker, captures console/page errors, and writes an E2E JSON result. Visual evidence is saved under `frontend/e2e-artifacts/`.

## License

Private and proprietary. All rights reserved.
