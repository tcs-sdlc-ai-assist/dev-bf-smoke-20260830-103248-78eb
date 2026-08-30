# Codebase Architectural Report

> **Auto-generated** by graphify knowledge graph analysis  
> **Purpose**: Dependency map, connection analysis, subsystem breakdown, and quality hotspots.

---

## 1. Executive Summary

- **Total Components**: `180`
- **Total Connections**: `338`
- **Subsystem Modules**: `19`
- **Dependency Types**: `11`

**Key Architectural Hubs:**

| # | Component | File | Type | Connections |
|---|-----------|------|------|-------------|
| 1 | `compilerOptions` | `frontend/tsconfig.json` | function | 18 |
| 2 | `CatalogRepository` | `backend/app/repositories/catalog_repository.py` | class | 16 |
| 3 | `routers/catalog.py` | `backend/app/routers/catalog.py` | file | 16 |
| 4 | `CatalogService` | `backend/app/services/catalog_service.py` | class | 15 |
| 5 | `main.py` | `backend/app/main.py` | file | 12 |
| 6 | `Title` | `backend/app/models/catalog.py` | class | 12 |
| 7 | `database.py` | `backend/app/core/database.py` | file | 11 |
| 8 | `conftest.py` | `backend/tests/conftest.py` | file | 11 |

---

## 2. Dependency & Connection Analysis

### Relationship Types

| Relationship | Count | Share |
|-------------|-------|-------|
| `contains` | 90 | 27% |
| `rationale_for` | 57 | 17% |
| `imports` | 57 | 17% |
| `references` | 48 | 14% |
| `imports_from` | 36 | 11% |
| `calls` | 20 | 6% |
| `method` | 8 | 2% |
| `re_exports` | 6 | 2% |
| `uses` | 6 | 2% |
| `inherits` | 5 | 1% |
| `extends` | 5 | 1% |

### Hub Dependency Diagram

```mermaid
flowchart TD
    frontend_tsconfig_compileroptions["compilerOptions"]
    backend_app_repositories_catalog_repository_catalogrepository["CatalogRepository"]
    backend_app_routers_catalog["routers/catalog.py"]
    backend_app_services_catalog_service_catalogservice["CatalogService"]
    backend_app_main["main.py"]
    backend_app_models_catalog_title["Title"]
    backend_app_core_database["database.py"]
    backend_tests_conftest["conftest.py"]
    backend_app_core_database <--> backend_app_main
    backend_app_core_database <--> backend_app_routers_catalog
    backend_app_core_database <--> backend_tests_conftest
    backend_app_main <--> backend_app_routers_catalog
    backend_app_main <--> backend_tests_conftest
    backend_app_models_catalog_title <--> backend_app_repositories_catalog_repository_catalogrepository
    backend_app_models_catalog_title <--> backend_tests_conftest
    backend_app_repositories_catalog_repository_catalogrepository <--> backend_app_routers_catalog
    backend_app_repositories_catalog_repository_catalogrepository <--> backend_app_services_catalog_service_catalogservice
    backend_app_routers_catalog <--> backend_app_services_catalog_service_catalogservice
```

### Most Connected Pairs

| Component A | Component B | Shared Connections |
|-------------|-------------|-------------------|
| `.__init__()` | `CatalogRepository` | 2 |
| `Expose the Lantern catalog application package.` | `app/__init__.py` | 1 |
| `config.py` | `core/__init__.py` | 1 |
| `Settings` | `core/__init__.py` | 1 |
| `Expose core configuration and persistence resources.` | `core/__init__.py` | 1 |
| `auth.py` | `playback_not_available()` | 1 |
| `FastAPI` | `auth.py` | 1 |
| `Reserve authentication boundaries for later protected features.` | `auth.py` | 1 |
| `Reject playback access until the playback feature is implemented. Raises:…` | `playback_not_available()` | 1 |
| `Settings` | `config.py` | 1 |

---

## 3. Subsystem & Module Breakdown

### 3.1 backend
**Nodes**: `27`  
**Files**: `backend/app/core/database.py`, `backend/app/repositories/__init__.py`, `backend/app/repositories/catalog_repository.py`, `backend/app/routers/__init__.py`, `backend/app/routers/catalog.py`, `backend/app/services/__init__.py` +2 more

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `CatalogRepository` | class | `backend/app/repositories/catalog_repository.py` | 16 |
| `routers/catalog.py` | file | `backend/app/routers/catalog.py` | 16 |
| `CatalogService` | class | `backend/app/services/catalog_service.py` | 15 |
| `list_titles()` | method | `backend/app/routers/catalog.py` | 10 |
| `catalog_service.py` | file | `backend/app/services/catalog_service.py` | 10 |
| `get_catalog_service()` | method | `backend/app/routers/catalog.py` | 9 |
| `catalog_repository.py` | file | `backend/app/repositories/catalog_repository.py` | 8 |
| `test_catalog_service.py` | file | `backend/tests/test_catalog_service.py` | 8 |
| `get_title()` | method | `backend/app/routers/catalog.py` | 7 |
| `get_session()` | method | `backend/app/core/database.py` | 6 |

**External dependencies:** `database.py` (2), `Title` (2), `schemas/catalog.py` (2), `CatalogTitle` (2), `CatalogTitlePage` (2)


### 3.2 backend
**Nodes**: `18`  
**Files**: `backend/app/core/database.py`, `backend/app/core/seed.py`, `backend/app/models/__init__.py`, `backend/app/models/catalog.py`, `backend/app/repositories/catalog_repository.py`, `backend/tests/conftest.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `Title` | class | `backend/app/models/catalog.py` | 12 |
| `conftest.py` | file | `backend/tests/conftest.py` | 11 |
| `models/catalog.py` | file | `backend/app/models/catalog.py` | 10 |
| `ContentType` | class | `backend/app/models/catalog.py` | 10 |
| `Base` | class | `backend/app/core/database.py` | 7 |
| `session_factory()` | method | `backend/tests/conftest.py` | 7 |
| `seeded_session()` | method | `backend/tests/conftest.py` | 7 |
| `seed.py` | file | `backend/app/core/seed.py` | 6 |
| `client()` | method | `backend/tests/conftest.py` | 6 |
| `models/__init__.py` | file | `backend/app/models/__init__.py` | 4 |

**External dependencies:** `database.py` (3), `CatalogRepository` (3), `seed_database()` (2), `main.py` (2), `catalog_repository.py` (2)


### 3.3 frontend/src
**Nodes**: `28`  
**Files**: `frontend/src/App.tsx`, `frontend/src/api/catalog.ts`, `frontend/src/components/catalog/CatalogRail.tsx`, `frontend/src/components/catalog/TitleCard.tsx`, `frontend/src/hooks/useCatalog.ts`, `frontend/src/main.tsx` +4 more

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `catalog.ts` | file | `frontend/src/api/catalog.ts` | 8 |
| `CatalogTitle` | class | `frontend/src/types.ts` | 8 |
| `CatalogRail.tsx` | class | `frontend/src/components/catalog/CatalogRail.tsx` | 7 |
| `useCatalog.ts` | file | `frontend/src/hooks/useCatalog.ts` | 7 |
| `CatalogPage.tsx` | class | `frontend/src/pages/CatalogPage.tsx` | 7 |
| `routes.tsx` | function | `frontend/src/routes.tsx` | 7 |
| `types.ts` | file | `frontend/src/types.ts` | 7 |
| `App.tsx` | class | `frontend/src/App.tsx` | 5 |
| `TitleCard.tsx` | class | `frontend/src/components/catalog/TitleCard.tsx` | 5 |
| `fetchCatalogTitles()` | method | `frontend/src/api/catalog.ts` | 4 |


### 3.4 frontend/tsconfig.json
**Nodes**: `25`  
**Files**: `frontend/tsconfig.json`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `compilerOptions` | function | `frontend/tsconfig.json` | 18 |
| `lib` | function | `frontend/tsconfig.json` | 4 |
| `include` | function | `frontend/tsconfig.json` | 3 |
| `tsconfig.json` | function | `frontend/tsconfig.json` | 2 |
| `target` | function | `frontend/tsconfig.json` | 1 |
| `useDefineForClassFields` | function | `frontend/tsconfig.json` | 1 |
| `DOM` | class | `frontend/tsconfig.json` | 1 |
| `DOM.Iterable` | class | `frontend/tsconfig.json` | 1 |
| `ES2020` | class | `frontend/tsconfig.json` | 1 |
| `allowJs` | function | `frontend/tsconfig.json` | 1 |


### 3.5 backend/app
**Nodes**: `12`  
**Files**: `backend/app/core/auth.py`, `backend/app/core/database.py`, `backend/app/core/seed.py`, `backend/app/main.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `main.py` | file | `backend/app/main.py` | 12 |
| `database.py` | file | `backend/app/core/database.py` | 11 |
| `seed_database()` | method | `backend/app/core/seed.py` | 6 |
| `lifespan()` | method | `backend/app/main.py` | 6 |
| `create_development_schema()` | method | `backend/app/core/database.py` | 4 |
| `dispose_engine()` | method | `backend/app/core/database.py` | 4 |
| `FastAPI` | class | `` | 4 |
| `auth.py` | file | `backend/app/core/auth.py` | 3 |
| `health()` | method | `backend/app/main.py` | 3 |
| `playback_not_available()` | method | `backend/app/core/auth.py` | 2 |

**External dependencies:** `routers/catalog.py` (3), `config.py` (2), `conftest.py` (2), `seed.py` (2), `Reserve authentication boundaries for later protected features.` (1)


### 3.6 frontend/package.json
**Nodes**: `20`  
**Files**: `frontend/package.json`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `package.json` | function | `frontend/package.json` | 7 |
| `dependencies` | function | `frontend/package.json` | 6 |
| `scripts` | function | `frontend/package.json` | 4 |
| `@vitejs/plugin-react` | function | `frontend/package.json` | 2 |
| `react` | function | `frontend/package.json` | 2 |
| `react-dom` | function | `frontend/package.json` | 2 |
| `react-router-dom` | function | `frontend/package.json` | 2 |
| `vite` | function | `frontend/package.json` | 2 |
| `name` | function | `frontend/package.json` | 1 |
| `private` | function | `frontend/package.json` | 1 |

**External dependencies:** `devDependencies` (1)


### 3.7 frontend/package.json
**Nodes**: `19`  
**Files**: `frontend/package.json`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `devDependencies` | function | `frontend/package.json` | 10 |
| `@playwright/test` | function | `frontend/package.json` | 2 |
| `@testing-library/jest-dom` | function | `frontend/package.json` | 2 |
| `@testing-library/react` | function | `frontend/package.json` | 2 |
| `@testing-library/user-event` | function | `frontend/package.json` | 2 |
| `@types/react` | function | `frontend/package.json` | 2 |
| `@types/react-dom` | function | `frontend/package.json` | 2 |
| `jsdom` | function | `frontend/package.json` | 2 |
| `typescript` | function | `frontend/package.json` | 2 |
| `vitest` | function | `frontend/package.json` | 2 |

**External dependencies:** `package.json` (1)


### 3.8 backend/app/core
**Nodes**: `8`  
**Files**: `backend/app/core/__init__.py`, `backend/app/core/config.py`, `backend/app/core/database.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `Settings` | class | `backend/app/core/config.py` | 6 |
| `config.py` | file | `backend/app/core/config.py` | 5 |
| `core/__init__.py` | file | `backend/app/core/__init__.py` | 3 |
| `.resolved_database_url()` | method | `backend/app/core/config.py` | 3 |
| `_prepare_sqlite_path()` | private | `backend/app/core/database.py` | 3 |
| `Path` | class | `` | 3 |
| `.cors_origin_list()` | method | `backend/app/core/config.py` | 2 |
| `BaseSettings` | class | `` | 1 |

**External dependencies:** `database.py` (2), `Expose core configuration and persistence resources.` (1), `Load application configuration from the environment.` (1), `main.py` (1), `Represent runtime configuration for the catalog service.` (1)


### 3.9 backend/tests/test_catalog_api.py
**Nodes**: `6`  
**Files**: `backend/tests/test_catalog_api.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `test_catalog_api.py` | file | `backend/tests/test_catalog_api.py` | 5 |
| `AsyncClient` | class | `` | 4 |
| `test_health_is_database_independent()` | method | `backend/tests/test_catalog_api.py` | 3 |
| `test_catalog_lists_only_published_titles_with_pagination()` | method | `backend/tests/test_catalog_api.py` | 3 |
| `test_catalog_rejects_invalid_pagination_bounds()` | method | `backend/tests/test_catalog_api.py` | 3 |
| `test_catalog_returns_404_for_missing_title()` | method | `backend/tests/test_catalog_api.py` | 3 |

**External dependencies:** `Test the public catalog HTTP contract.` (1), `Ensure liveness stays available without a catalog query.` (1), `Ensure list responses use the documented page wrapper and visibility rule.` (1), `Ensure page parameters enforce their documented constraints.` (1), `Ensure unavailable resources use an explicit not-found response.` (1)


### 3.10 backend/app/schemas
**Nodes**: `5`  
**Files**: `backend/app/schemas/__init__.py`, `backend/app/schemas/catalog.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `schemas/catalog.py` | file | `backend/app/schemas/catalog.py` | 8 |
| `CatalogTitle` | class | `backend/app/schemas/catalog.py` | 7 |
| `CatalogTitlePage` | class | `backend/app/schemas/catalog.py` | 7 |
| `schemas/__init__.py` | file | `backend/app/schemas/__init__.py` | 4 |
| `BaseModel` | class | `` | 2 |

**External dependencies:** `ContentType` (3), `routers/catalog.py` (3), `catalog_service.py` (3), `models/catalog.py` (1), `Expose public catalog response schemas.` (1)


### 3.11 backend/app/repositories/catalog_repository.py
**Nodes**: `2`  
**Files**: `backend/app/repositories/catalog_repository.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `.__init__()` | method | `backend/app/repositories/catalog_repository.py` | 3 |
| `AsyncSession` | class | `` | 1 |

**External dependencies:** `CatalogRepository` (1), `Initialize the repository with a request-scoped session. Args: session: Active…` (1)


### 3.12 backend/app/services/catalog_service.py
**Nodes**: `2`  
**Files**: `backend/app/services/catalog_service.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `.get_title()` | method | `backend/app/services/catalog_service.py` | 3 |
| `CatalogTitle` | class | `` | 1 |

**External dependencies:** `CatalogService` (1), `Return a published title when available. Args: title_id: Public title UUID…` (1)


### 3.13 backend/app/services/catalog_service.py
**Nodes**: `2`  
**Files**: `backend/app/services/catalog_service.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `.list_titles()` | method | `backend/app/services/catalog_service.py` | 3 |
| `CatalogTitlePage` | class | `` | 1 |

**External dependencies:** `CatalogService` (1), `Return a bounded page of published titles. Args: limit: Maximum result count.…` (1)


### 3.14 backend/app/__init__.py
**Nodes**: `1`  
**Files**: `backend/app/__init__.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `app/__init__.py` | file | `backend/app/__init__.py` | 1 |

**External dependencies:** `Expose the Lantern catalog application package.` (1)


### 3.15 backend/tests/__init__.py
**Nodes**: `1`  
**Files**: `backend/tests/__init__.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `tests/__init__.py` | file | `backend/tests/__init__.py` | 1 |

**External dependencies:** `Contain catalog service and API tests.` (1)


### 3.16 frontend/src
**Nodes**: `1`  
**Files**: `frontend/src/test-setup.ts`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `test-setup.ts` | file | `frontend/src/test-setup.ts` | 0 |


### 3.17 frontend/src
**Nodes**: `1`  
**Files**: `frontend/src/vite-env.d.ts`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `vite-env.d.ts` | file | `frontend/src/vite-env.d.ts` | 0 |


### 3.18 frontend
**Nodes**: `1`  
**Files**: `frontend/vite.config.ts`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `vite.config.ts` | file | `frontend/vite.config.ts` | 0 |


### 3.19 frontend
**Nodes**: `1`  
**Files**: `frontend/vitest.config.ts`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `vitest.config.ts` | file | `frontend/vitest.config.ts` | 0 |


---

## 4. API Reference

Public classes and functions by subsystem.

### backend

| Name | Type | File | Connections |
|------|------|------|-------------|
| `CatalogRepository` | class | `backend/app/repositories/catalog_repository.py` | 16 |
| `CatalogService` | class | `backend/app/services/catalog_service.py` | 15 |
| `Depends` | class | `` | 3 |
| `AsyncSession` | class | `` | 3 |
| `get` | function | `` | 2 |
| `AsyncSession` | class | `` | 1 |
| `AsyncSession` | class | `` | 1 |
| `Query` | class | `` | 1 |

### backend

| Name | Type | File | Connections |
|------|------|------|-------------|
| `Title` | class | `backend/app/models/catalog.py` | 12 |
| `ContentType` | class | `backend/app/models/catalog.py` | 10 |
| `Base` | class | `backend/app/core/database.py` | 7 |
| `fixture` | function | `` | 3 |
| `async_sessionmaker` | function | `` | 3 |
| `AsyncSession` | class | `` | 3 |
| `DeclarativeBase` | class | `` | 1 |
| `str` | function | `` | 1 |

### frontend/src

| Name | Type | File | Connections |
|------|------|------|-------------|
| `CatalogTitle` | class | `frontend/src/types.ts` | 8 |
| `CatalogRail.tsx` | class | `frontend/src/components/catalog/CatalogRail.tsx` | 7 |
| `CatalogPage.tsx` | class | `frontend/src/pages/CatalogPage.tsx` | 7 |
| `routes.tsx` | function | `frontend/src/routes.tsx` | 7 |
| `App.tsx` | class | `frontend/src/App.tsx` | 5 |
| `TitleCard.tsx` | class | `frontend/src/components/catalog/TitleCard.tsx` | 5 |
| `CatalogPage()` | class | `frontend/src/pages/CatalogPage.tsx` | 4 |
| `CatalogPage.test.tsx` | class | `frontend/src/pages/CatalogPage.test.tsx` | 3 |

### frontend/tsconfig.json

| Name | Type | File | Connections |
|------|------|------|-------------|
| `compilerOptions` | function | `frontend/tsconfig.json` | 18 |
| `lib` | function | `frontend/tsconfig.json` | 4 |
| `include` | function | `frontend/tsconfig.json` | 3 |
| `tsconfig.json` | function | `frontend/tsconfig.json` | 2 |
| `target` | function | `frontend/tsconfig.json` | 1 |
| `useDefineForClassFields` | function | `frontend/tsconfig.json` | 1 |
| `DOM` | class | `frontend/tsconfig.json` | 1 |
| `DOM.Iterable` | class | `frontend/tsconfig.json` | 1 |

### backend/app

| Name | Type | File | Connections |
|------|------|------|-------------|
| `FastAPI` | class | `` | 4 |
| `AsyncSession` | class | `` | 1 |
| `get` | function | `` | 1 |

### frontend/package.json

| Name | Type | File | Connections |
|------|------|------|-------------|
| `package.json` | function | `frontend/package.json` | 7 |
| `dependencies` | function | `frontend/package.json` | 6 |
| `scripts` | function | `frontend/package.json` | 4 |
| `@vitejs/plugin-react` | function | `frontend/package.json` | 2 |
| `react` | function | `frontend/package.json` | 2 |
| `react-dom` | function | `frontend/package.json` | 2 |
| `react-router-dom` | function | `frontend/package.json` | 2 |
| `vite` | function | `frontend/package.json` | 2 |

### frontend/package.json

| Name | Type | File | Connections |
|------|------|------|-------------|
| `devDependencies` | function | `frontend/package.json` | 10 |
| `@playwright/test` | function | `frontend/package.json` | 2 |
| `@testing-library/jest-dom` | function | `frontend/package.json` | 2 |
| `@testing-library/react` | function | `frontend/package.json` | 2 |
| `@testing-library/user-event` | function | `frontend/package.json` | 2 |
| `@types/react` | function | `frontend/package.json` | 2 |
| `@types/react-dom` | function | `frontend/package.json` | 2 |
| `jsdom` | function | `frontend/package.json` | 2 |

### backend/app/core

| Name | Type | File | Connections |
|------|------|------|-------------|
| `Settings` | class | `backend/app/core/config.py` | 6 |
| `Path` | class | `` | 3 |
| `BaseSettings` | class | `` | 1 |

### backend/tests/test_catalog_api.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `AsyncClient` | class | `` | 4 |

### backend/app/schemas

| Name | Type | File | Connections |
|------|------|------|-------------|
| `CatalogTitle` | class | `backend/app/schemas/catalog.py` | 7 |
| `CatalogTitlePage` | class | `backend/app/schemas/catalog.py` | 7 |
| `BaseModel` | class | `` | 2 |

### backend/app/repositories/catalog_repository.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `AsyncSession` | class | `` | 1 |

### backend/app/services/catalog_service.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `CatalogTitle` | class | `` | 1 |

### backend/app/services/catalog_service.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `CatalogTitlePage` | class | `` | 1 |

---

## 5. Code Quality & Architectural Risk Hotspots

### Component Type Distribution

| Type | Count | Share |
|------|-------|-------|
| function | 71 | 39% |
| class | 47 | 26% |
| method | 32 | 18% |
| file | 29 | 16% |
| private | 1 | 1% |

### High-Connectivity Hotspots

**3** component(s) with >15 connections:

| Component | File | Connections |
|-----------|------|-------------|
| `compilerOptions` | `frontend/tsconfig.json` | 18 |
| `CatalogRepository` | `backend/app/repositories/catalog_repository.py` | 16 |
| `routers/catalog.py` | `backend/app/routers/catalog.py` | 16 |

### Dependency Cycles

**112** circular dependency loop(s) detected:

| # | Cycle Path |
|---|-----------|
| 1 | `frontend_src_api_catalog → frontend_src_types → frontend_src_types_catalogtitlepage` |
| 2 | `frontend_src_api_catalog → frontend_src_types_catalogtitle → frontend_src_types` |
| 3 | `frontend_src_components_catalog_catalograil → frontend_src_types_catalogtitle → frontend_src_types` |
| 4 | `frontend_src_components_catalog_titlecard → frontend_src_types_catalogtitle → frontend_src_types` |
| 5 | `frontend_src_hooks_usecatalog → frontend_src_types_catalogtitle → frontend_src_types` |
| 6 | `frontend_src_hooks_usecatalog → frontend_src_hooks_usecatalog_usecatalogresult → frontend_src_types_catalogtitle` |
| 7 | `frontend_src_components_catalog_titlecard → frontend_src_components_catalog_titlecard_titlecardprops → frontend_src_types_catalogtitle` |
| 8 | `frontend_src_components_catalog_catalograil → frontend_src_components_catalog_catalograil_catalograilprops → frontend_src_types_catalogtitle` |
| 9 | `frontend_src_api_catalog → frontend_src_hooks_usecatalog → frontend_src_types` |
| 10 | `frontend_src_components_catalog_catalograil → frontend_src_pages_catalogpage → frontend_src_hooks_usecatalog → frontend_src_types` |

### Orphaned Components

**4** isolated node(s) with no connections:

| Component | File |
|-----------|------|
| `test-setup.ts` | `frontend/src/test-setup.ts` |
| `vite-env.d.ts` | `frontend/src/vite-env.d.ts` |
| `vite.config.ts` | `frontend/vite.config.ts` |
| `vitest.config.ts` | `frontend/vitest.config.ts` |

---

## 6. How to Navigate

1. **Interactive D3 Map** — open `graph.html` to explore node connections visually.
2. **Knowledge Graph Queries** — use MCP tools (`graph_query`, `graph_explain_node`, `graph_impact_radius`).
