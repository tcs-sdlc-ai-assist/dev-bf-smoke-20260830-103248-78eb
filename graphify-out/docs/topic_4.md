# Community 4

## Contents

- [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning)
- [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly)
- [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization)
- [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation)
- [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination)
- [6. Development Schema Creation](#6-development-schema-creation)
- [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal)
- [8. Service Health Status Reporting](#8-service-health-status-reporting)
- [Related topics](#related-topics)
- [Slice relationships](#slice-relationships)
- [Area flow](#area-flow)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

This area owns application startup, asynchronous database resource management, development data initialization, and protected playback token validation. It establishes the runtime lifecycle for catalog discovery services, exposes a health status response, and coordinates persistence setup and teardown. It integrates configuration and route capabilities documented in Community 0, Community 1, and Community 7.

### Slice relationships

```mermaid
flowchart TD
  backend_app_core_auth["auth.py"] -->|imports_from| fastapi["fastapi"]
  backend_app_core_auth["auth.py"] -->|rationale_for| backend_app_core_auth_rationale_1["backend_app_core_auth_rationale_1"]
  backend_app_core_database["database.py"] -->|contains| backend_app_core_database_create_development_schema["create_development_schema#40;#41;"]
  backend_app_core_database["database.py"] -->|contains| backend_app_core_database_dispose_engine["dispose_engine#40;#41;"]
  backend_app_core_database["database.py"] -->|rationale_for| backend_app_core_database_rationale_1["backend_app_core_database_rationale_1"]
  backend_app_core_database["database.py"] -->|imports_from| backend_app_main["main.py"]
  backend_app_core_database_create_development_schema["create_development_schema#40;#41;"] -->|rationale_for| backend_app_core_database_rationale_43["backend_app_core_database_rationale_43"]
  backend_app_core_database_create_development_schema["create_development_schema#40;#41;"] -->|imports| backend_app_main["main.py"]
  backend_app_core_database_create_development_schema["create_development_schema#40;#41;"] -->|calls| backend_app_main_lifespan["lifespan#40;#41;"]
  backend_app_core_database_dispose_engine["dispose_engine#40;#41;"] -->|rationale_for| backend_app_core_database_rationale_49["backend_app_core_database_rationale_49"]
  backend_app_core_database_dispose_engine["dispose_engine#40;#41;"] -->|imports| backend_app_main["main.py"]
  backend_app_core_database_dispose_engine["dispose_engine#40;#41;"] -->|calls| backend_app_main_lifespan["lifespan#40;#41;"]
  backend_app_core_seed_seed_database["seed_database#40;#41;"] -->|references| backend_app_core_seed_py_asyncsession["backend_app_core_seed_py_asyncsession"]
  backend_app_core_seed_seed_database["seed_database#40;#41;"] -->|imports| backend_app_main["main.py"]
  backend_app_core_seed_seed_database["seed_database#40;#41;"] -->|calls| backend_app_main_lifespan["lifespan#40;#41;"]
  backend_app_main["main.py"] -->|contains| backend_app_main_health["health#40;#41;"]
  backend_app_main["main.py"] -->|contains| backend_app_main_lifespan["lifespan#40;#41;"]
  backend_app_main["main.py"] -->|imports_from| fastapi["fastapi"]
  backend_app_main["main.py"] -->|rationale_for| backend_app_main_rationale_1["backend_app_main_rationale_1"]
  backend_app_main_lifespan["lifespan#40;#41;"] -->|references| fastapi["fastapi"]
  backend_app_main_py_get["backend_app_main_py_get"] -->|references| backend_app_main_health["health#40;#41;"]
```

### Area flow

```mermaid
flowchart TD
  backend_app_main --> backend_app_main_lifespan
  backend_app_main --> backend_app_main_health
  backend_app_core_database --> backend_app_core_database_create_development_schema
  backend_app_core_database --> backend_app_core_database_dispose_engine
  backend_app_main_lifespan --> backend_app_core_database_create_development_schema
  backend_app_main_lifespan --> backend_app_core_seed_seed_database
  backend_app_main_lifespan --> backend_app_core_database_dispose_engine
```

## 1. Asynchronous Database Resource Provisioning

### Business Requirement

The system shall provision reusable asynchronous SQLAlchemy database resources, safely prepare file-backed SQLite storage, provide request-scoped sessions, create development schemas, and release pooled connections during shutdown so that persistence consumers can access configured storage reliably without managing engine or session lifecycles themselves.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-4.1 | The system shall create missing parent directories before connecting when the configured database URL identifies a file-backed SQLite database, and shall not create directories for in-memory SQLite databases, as implemented by `_prepare_sqlite_path` in backend/app/core/database.py:19-21. | High |
| FR-4.2 | The system shall create an asynchronous SQLAlchemy engine using the resolved configured database URL and shall apply `check_same_thread: false` only when that URL begins with `sqlite`, as implemented in backend/app/core/database.py:29-31. | Critical |
| FR-4.3 | The system shall yield an `AsyncSession` from the configured session factory and shall close that session after the consumer completes by using an asynchronous context manager in `get_session` at backend/app/core/database.py:36-39. | Critical |
| FR-4.4 | The system shall configure the asynchronous session factory with `expire_on_commit=False` so that committed object state remains available to the session consumer after commit, as configured in backend/app/core/database.py:33. | High |
| FR-4.5 | The system shall create all tables registered in the declarative base metadata through an asynchronous engine transaction when development schema creation is requested, as implemented by `create_development_schema` in backend/app/core/database.py:42-45. | High |
| FR-4.6 | The system shall dispose of the asynchronous engine to release pooled database connections when resource shutdown is requested, as implemented by `dispose_engine` in backend/app/core/database.py:48-50. | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-4.1 | Only file-backed SQLite database URLs require local parent-directory preparation; in-memory SQLite URLs are excluded. |
| BR-4.2 | Schema creation operates on the metadata registered through the declarative base. |

### Process Flow

1. **Resolve and Prepare Database Storage**: At module initialization, the system evaluates the resolved database URL and prepares the parent directory when the target is a file-backed SQLite database.
2. **Initialize Engine and Session Factory**: The system creates an asynchronous engine from the configured URL and initializes an asynchronous session factory for persistence consumers.
3. **Serve a Database Session**: When a consumer requests a session, the system opens an asynchronous session, yields it for database work, and closes it when the consumer completes.
4. **Create Development Tables**: When development schema setup is invoked, the system opens an engine transaction and creates all tables registered in the declarative metadata.
5. **Dispose Resources**: When shutdown cleanup is invoked, the system disposes the engine and releases its pooled database connections.

## 2. Catalog Discovery Application Assembly

### Business Requirement

The system shall assemble and operate the Lantern Catalog API so that catalog discovery and playback capabilities are available through a single FastAPI application, database resources are initialized and released with the application lifecycle, optional development seed data is applied according to configuration, browser access is constrained by configured CORS policy, and process health can be checked independently of database availability.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-4.1 | The system shall initialize the development database schema when the application lifespan starts before optional seed data is processed. Cite backend/app/main.py:19. | Critical |
| FR-4.2 | The system shall seed the database during startup only when the seed_on_startup setting is enabled, and shall provide the seed operation with an asynchronous database session. Cite backend/app/main.py:20-22. | High |
| FR-4.3 | The system shall dispose of the database engine when the application lifespan ends so that database resources are released during shutdown. Cite backend/app/main.py:23-24. | Critical |
| FR-4.4 | The system shall include the catalog router in the application so that catalog discovery endpoints are published. Cite backend/app/main.py:29. | Critical |
| FR-4.5 | The system shall include the playback router in the application so that playback endpoints are published. Cite backend/app/main.py:30. | High |
| FR-4.6 | The system shall apply CORS middleware using the configured origin list, shall permit GET and POST cross-origin methods, shall allow request headers, and shall not allow cross-origin credentials. Cite backend/app/main.py:28. | High |
| FR-4.7 | The system shall return HTTP 200 from GET /api/health with a status value of ok without requiring a database operation. Cite backend/app/main.py:33-36. | High |

### Data Contract Examples

**Health Check Success Response:**

```json
{
  "status": "ok"
}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-4.1 | Startup seed data shall be applied only when the seed_on_startup configuration setting is enabled. Cite backend/app/main.py:20-22. |
| BR-4.2 | Health reporting shall remain independent of database availability by returning a fixed liveness response without a database call. Cite backend/app/main.py:34-36. |

### Process Flow

1. **Application Construction**: The service creates a FastAPI application named Lantern Catalog API and associates it with the lifespan handler.
2. **Startup Initialization**: When the application starts, the lifespan handler initializes the development schema and evaluates whether startup seeding is enabled.
3. **Optional Data Seeding**: When seeding is enabled, the service opens an asynchronous SessionLocal session and seeds the database before yielding control to the running application.
4. **API Availability**: The application applies its CORS policy, publishes catalog and playback routers, and responds to GET /api/health with a database-independent liveness result.
5. **Shutdown Cleanup**: When the application lifespan ends, the service disposes of the database engine.

## 3. Development Catalog and Account Data Initialization

### Business Requirement

The system shall initialize credible development catalog and demo account data so that development environments have a usable authenticated account, profiles, subscription entitlement, and sample titles while preserving an already populated catalog. Initialization must be repeatable without replacing existing catalog records, enabling dependent application capabilities to operate against predictable development data.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-4.1 | The system shall parse the configured demo account identifier as a UUID before creating or locating the demo account, so initialization uses the configured account identity. backend/app/core/seed.py:24 | Critical |
| FR-4.2 | The system shall query for the configured Account and create the demo account only when no account exists for that identifier. backend/app/core/seed.py:25-26 | Critical |
| FR-4.3 | The system shall attach an active STANDARD subscription to a newly created demo account with a 30-day current period, a maximum of two concurrent streams, and a 1080p maximum resolution. backend/app/core/seed.py:27 | High |
| FR-4.4 | The system shall add configured adult and kids profiles to a newly created demo account, including profile names, avatar URLs, kids-profile flags, and maturity-rating ceilings. backend/app/core/seed.py:28-31 | High |
| FR-4.5 | The system shall check whether any Title exists and, when catalog data is already present, commit pending account initialization and return without inserting sample titles. backend/app/core/seed.py:33-36 | Critical |
| FR-4.6 | The system shall insert the defined sample Title records when the catalog is empty, including content type, descriptive metadata, media URLs, genres, credited people, and publication state. backend/app/core/seed.py:37-43 | High |
| FR-4.7 | The system shall commit the session after inserting the sample catalog titles so that initialized development data is persisted. backend/app/core/seed.py:44 | Critical |
| FR-4.8 | The system shall roll back the session and log a warning when an OSError or ValueError occurs during initialization, preventing partial changes from those handled failures. backend/app/core/seed.py:45-47 | High |

### Security Gaps & Considerations (Identified in Code)

- **Hard-coded demo authentication value** (FR-4.2): The seed routine assigns the literal value "demo-token-authenticated" to the password_hash field for a verified demo account. If this initialization path is enabled outside an isolated development environment, the predictable credential material could permit unauthorized access to the seeded account. (`backend/app/core/seed.py:26`)

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Concurrency | The seeded active STANDARD subscription shall limit the demo account to a maximum of two concurrent streams. | backend/app/core/seed.py:27 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-4.1 | The catalog seed shall not add sample titles when at least one Title already exists. |
| BR-4.2 | A newly initialized demo account shall receive one active STANDARD subscription with a 30-day current period. |
| BR-4.3 | The demo account shall include separate adult and kids profiles with distinct maturity-rating ceilings. |

### Process Flow

1. **Resolve demo configuration**: The routine reads the configured demo account identifier and converts it to a UUID for account lookup.
2. **Initialize demo account data**: When the configured account does not exist, the routine creates the verified demo account, attaches its active subscription, and adds adult and kids profiles.
3. **Check catalog state**: The routine queries for an existing title and ends after committing pending account changes when catalog data is already present.
4. **Insert sample catalog**: When the catalog is empty, the routine adds the defined movie and series titles, including both published titles and the unpublished Archive 19 title.
5. **Persist or recover**: The routine commits successful initialization; for handled operating-system or value errors, it rolls back the session and records a warning.

## 4. Protected Playback Bearer Token Validation

### Business Requirement

The system shall protect playback access by validating each supplied Authorization header against the configured demo bearer token and by returning a typed demo account identity only after successful validation. This ensures that protected playback capabilities reject absent or invalid credentials before they can act on behalf of the configured demo account.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-4.1 | The system shall accept the Authorization request header as an optional string value when resolving the demo identity dependency. backend/app/core/auth.py:17 | High |
| FR-4.2 | The system shall construct the only accepted credential in the exact form `Bearer {settings.demo_access_token}` using the configured demo access token. backend/app/core/auth.py:29 | Critical |
| FR-4.3 | The system shall reject a request when the Authorization header does not exactly match the configured bearer credential, including when the header is absent. backend/app/core/auth.py:30 | Critical |
| FR-4.4 | The system shall return an HTTP 401 Unauthorized error with the detail `Invalid or missing bearer token.` when bearer-token validation fails. backend/app/core/auth.py:31 | Critical |
| FR-4.5 | The system shall return a `DemoIdentity` containing the configured demo account identifier converted to a UUID only after the bearer token has been validated. backend/app/core/auth.py:32 | High |

### Security Gaps & Considerations (Identified in Code)

- **Bearer Token Has No Validation of Expiry or Claims** (FR-4.2, FR-4.3): The authentication check accepts a credential solely through exact equality with the configured demo access token. The shown validation path does not evaluate token expiry, issuer, audience, scopes, or per-request claims; a matching configured token remains accepted by this capability until the configured value changes. (`backend/app/core/auth.py:29`)

### Data Contract Examples

**Authenticated Demo Identity:**

```python
DemoIdentity(account_id=UUID(settings.demo_account_id))
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Security | The authentication check shall fail closed for every Authorization value that is not an exact match for the configured bearer credential, returning HTTP 401 rather than an identity. | backend/app/core/auth.py:30-31 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-4.1 | Only the configured demo bearer token authorizes use of the configured demo account identity. |
| BR-4.2 | An absent Authorization header is treated the same as an invalid bearer token. |

### Process Flow

1. **Receive Authorization Header**: The authentication dependency receives the raw Authorization header, which may be absent.
2. **Build Expected Credential**: The system combines the `Bearer` scheme with the configured demo access token to form the required authorization value.
3. **Validate Credential**: The system compares the received header with the expected credential and immediately raises HTTP 401 when they differ.
4. **Create Authenticated Identity**: After successful validation, the system converts the configured demo account identifier to a UUID and returns it in a `DemoIdentity`.

## 5. Application Startup and Shutdown Coordination

### Business Requirement

The system shall prepare the local database schema before the API accepts work, optionally seed catalog data when startup seeding is enabled, and release database-engine resources during shutdown so that the Lantern Catalog API starts with the required local data state and does not retain database resources after the process ends.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-4.1 | The system shall await development-schema creation before yielding control to the FastAPI application, ensuring that startup initialization completes before API request handling begins. backend/app/main.py:19 | Critical |
| FR-4.2 | The system shall seed the database only when the configured seed_on_startup setting is enabled. backend/app/main.py:20 | High |
| FR-4.3 | The system shall open a SessionLocal asynchronous session for startup seeding and shall execute seed_database within that session's managed context. backend/app/main.py:21-22 | High |
| FR-4.4 | The system shall yield application lifetime control only after schema initialization and any enabled database seeding have completed. backend/app/main.py:23 | Critical |
| FR-4.5 | The system shall await disposal of the database engine after the application lifetime ends. backend/app/main.py:24 | High |

### Security Gaps & Considerations (Identified in Code)

- **Development Schema Creation Is Unconditionally Invoked** (FR-4.1): The lifecycle routine invokes create_development_schema on every application startup without an environment-specific guard in this excerpt. A deployment using production database settings could therefore execute development schema behavior against that configured database. backend/app/main.py:19 (`backend/app/main.py:19`)

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-4.1 | Database seeding is conditional on the seed_on_startup configuration setting. |
| BR-4.2 | Development schema initialization occurs before the application enters its active lifetime. |

### Process Flow

1. **Begin Application Startup**: The FastAPI lifespan routine starts and awaits creation of the development schema.
2. **Evaluate Seed Configuration**: The routine checks whether seed_on_startup is enabled and skips database seeding when it is disabled.
3. **Seed Within a Database Session**: When seeding is enabled, the routine opens an asynchronous SessionLocal session and passes it to seed_database.
4. **Run the Application**: After initialization and any enabled seeding complete, the routine yields control for the application lifetime.
5. **Dispose Database Resources**: When the application lifetime ends, the routine awaits dispose_engine to release database-engine resources.

## 6. Development Schema Creation

### Business Requirement

The system shall initialize the persistence schema by creating all tables registered in the application declarative metadata when development schema creation is invoked. This capability ensures that a configured development SQLite environment, and composed Postgres environments, can persist application data before dependent workflows execute.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-4.1 | The system shall begin an asynchronous engine transaction before performing schema creation so that metadata operations execute through an active database connection. backend/app/core/database.py:44 | Critical |
| FR-4.2 | The system shall invoke the declarative metadata create-all operation to create tables registered under Base.metadata. backend/app/core/database.py:45 | Critical |
| FR-4.3 | The system shall execute the synchronous SQLAlchemy metadata creation operation through the asynchronous connection run_sync bridge. backend/app/core/database.py:45 | High |
| FR-4.4 | The system shall await completion of the metadata creation operation before create_development_schema returns to its caller. backend/app/core/database.py:45 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-4.1 | Schema creation shall be additive through Base.metadata.create_all and shall not perform table deletion or schema teardown. |
| BR-4.2 | The schema shall be derived from the persistence models registered in Base.metadata at the time create_development_schema is invoked. |

### Process Flow

1. **Invoke Development Schema Creation**: An initialization workflow invokes create_development_schema to prepare persistence tables for the configured database environment.
2. **Begin Database Connection Scope**: The function opens an asynchronous transaction scope using engine.begin before issuing schema operations. backend/app/core/database.py:44
3. **Apply Registered Metadata**: The active connection runs Base.metadata.create_all through run_sync, creating tables represented by registered declarative metadata. backend/app/core/database.py:45
4. **Return After Completion**: The function returns only after the awaited metadata operation completes and the engine connection scope exits. backend/app/core/database.py:44-45

## 7. Database Engine Shutdown Disposal

### Business Requirement

The system shall release pooled asynchronous database connections during application shutdown so that database resources associated with the configured engine are not retained after the service stops. The shutdown operation shall use the shared asynchronous SQLAlchemy engine and complete its disposal before reporting completion, as implemented by `dispose_engine()` in backend/app/core/database.py:48-50.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-4.1 | The system shall provide an asynchronous `dispose_engine()` operation for shutdown handling so that callers can await database-engine resource release; the operation is declared as `async def dispose_engine() -> None` in backend/app/core/database.py:48. | Critical |
| FR-4.2 | The system shall dispose the shared configured SQLAlchemy engine when `dispose_engine()` executes, using `await engine.dispose()` in backend/app/core/database.py:50. | Critical |
| FR-4.3 | The system shall await completion of engine disposal before the shutdown operation returns, ensuring that pooled database connections are released by the awaited disposal call in backend/app/core/database.py:50. | High |
| FR-4.4 | The system shall complete database-engine disposal without returning a data payload, as defined by the `None` return annotation on `dispose_engine()` in backend/app/core/database.py:48. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-4.1 | Database-engine disposal applies to the shared engine configured for the application and releases its pooled connections. |

### Process Flow

1. **Begin Shutdown Disposal**: The application shutdown workflow invokes the asynchronous `dispose_engine()` operation.
2. **Target the Shared Engine**: The operation uses the module-level `engine` instance created for the configured database connection.
3. **Release Pooled Connections**: The operation awaits `engine.dispose()` to release pooled database connections.
4. **Complete Shutdown Cleanup**: After disposal completes, the asynchronous operation returns no payload and allows the shutdown workflow to continue.

## 8. Service Health Status Reporting

### Business Requirement

The system shall provide a database-independent service liveness response so deployment platforms, operators, and dependent services can confirm that the Lantern Catalog API process is available without requiring catalog, playback, or database operations.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-4.1 | The system shall expose a health-check operation at the /api/health route for process-status verification, as implemented by health() in backend/app/main.py:34. | Critical |
| FR-4.2 | The system shall return HTTP 200 for a successful health-check request, as specified by the health endpoint declaration in backend/app/main.py:34. | Critical |
| FR-4.3 | The system shall return a response payload whose status value is "ok" when the health-check operation completes, as returned by health() in backend/app/main.py:34. | High |
| FR-4.4 | The system shall report process liveness without querying or requiring database availability, as stated by the database-independent liveness behavior of health() in backend/app/main.py:34. | High |
| FR-4.5 | The system shall handle the health-check operation asynchronously so it conforms to the application's asynchronous request-processing model, as declared by async health() in backend/app/main.py:34. | Medium |

### Data Contract Examples

**Health Check Success Response:**

```json
{"status":"ok"}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-4.1 | A successful health check represents process liveness only and shall not represent database availability. |

### Process Flow

1. **Receive Health Check Request**: The application receives a request for the /api/health health-check operation.
2. **Invoke Liveness Handler**: The application invokes the asynchronous health() handler defined in backend/app/main.py:34 without performing a database operation.
3. **Return Liveness Response**: The handler returns an HTTP 200 response containing the status value "ok" to indicate that the process is live.

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 0 | imports_from | backend_app_core_auth | backend_app_routers_playback | backend/app/core/auth.py:1 |
| Community 0 | imports_from | backend_app_core_database | backend_app_routers_playback | backend/app/core/database.py:1 |
| Community 0 | imports_from | backend_app_main | backend_app_routers_playback | backend/app/main.py:1 |
| Community 0 | imports_from | fastapi | backend_app_routers_playback |  |
| Community 1 | calls | backend_app_core_seed_seed_database | backend_app_models_catalog_title | backend/app/core/seed.py:17 |
| Community 0 | calls | backend_app_core_seed_seed_database | backend_app_models_account_profile | backend/app/core/seed.py:17 |
| Community 0 | calls | backend_app_core_seed_seed_database | backend_app_models_account_subscription | backend/app/core/seed.py:17 |
| Community 0 | imports_from | backend_app_core_database | backend_app_routers_catalog | backend/app/core/database.py:1 |
| Community 0 | imports_from | backend_app_main | backend_app_routers_catalog | backend/app/main.py:1 |
| Community 0 | imports_from | fastapi | backend_app_routers_catalog |  |
| Community 0 | imports_from | backend_app_core_database | backend_app_models_account | backend/app/core/database.py:1 |
| Community 0 | calls | backend_app_core_seed_seed_database | backend_app_models_account_account | backend/app/core/seed.py:17 |
| Community 1 | imports_from | backend_app_core_database | backend_app_models_catalog | backend/app/core/database.py:1 |
| Community 7 | imports_from | backend_app_core_auth | backend_app_core_config | backend/app/core/auth.py:1 |
| Community 7 | imports_from | backend_app_core_config | backend_app_core_database | backend/app/core/database.py:1 |
| Community 7 | imports_from | backend_app_core_config | backend_app_main | backend/app/main.py:1 |
| Community 1 | contains | backend_app_core_database | backend_app_core_database_base | backend/app/core/database.py:1 |
| Community 1 | contains | backend_app_core_seed | backend_app_core_seed_seed_database | backend/app/core/seed.py:17 |
| Community 1 | imports_from | backend_app_core_seed | backend_app_main | backend/app/main.py:1 |
| Community 1 | imports_from | backend_app_core_database | backend_tests_conftest | backend/app/core/database.py:1 |

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-4.1 | Prepare File-Backed SQLite Storage | High | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| FR-4.2 | Create an Asynchronous Database Engine | Critical | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| FR-4.3 | Provide Request-Scoped Database Sessions | Critical | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| FR-4.4 | Preserve Committed Object State in Sessions | High | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| FR-4.5 | Create Development Schema Tables | High | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| FR-4.6 | Release Database Connections | High | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| BR-4.1 | Only file-backed SQLite database URLs require local parent-directory preparation; in-memory SQLite URLs are excluded. |  | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| BR-4.2 | Schema creation operates on the metadata registered through the declarative base. |  | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| FR-4.1 | Initialize Development Schema at Startup | Critical | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| FR-4.2 | Apply Configured Startup Seed Data | High | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| FR-4.3 | Release Database Resources at Shutdown | Critical | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| FR-4.4 | Publish Catalog and Playback APIs | Critical | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| FR-4.5 | Publish Playback APIs | High | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| FR-4.6 | Enforce Configured Browser Access Policy | High | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| FR-4.7 | Provide Database-Independent Health Status | High | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| BR-4.1 | Startup seed data shall be applied only when the seed_on_startup configuration setting is enabled. Cite backend/app/main.py:20-22. |  | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| BR-4.2 | Health reporting shall remain independent of database availability by returning a fixed liveness response without a database call. Cite backend/app/main.py:34-36. |  | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| FR-4.1 | Resolve the configured demo account identity | Critical | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| FR-4.2 | Create the demo account only when absent | Critical | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| FR-4.3 | Provision active standard subscription access | High | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| FR-4.4 | Provision adult and kids profiles | High | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| FR-4.5 | Preserve an existing catalog | Critical | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| FR-4.6 | Initialize published and unpublished catalog titles | High | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| FR-4.7 | Commit completed initialization | Critical | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| FR-4.8 | Rollback handled initialization failures | High | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| BR-4.1 | The catalog seed shall not add sample titles when at least one Title already exists. |  | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| BR-4.2 | A newly initialized demo account shall receive one active STANDARD subscription with a 30-day current period. |  | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| BR-4.3 | The demo account shall include separate adult and kids profiles with distinct maturity-rating ceilings. |  | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| FR-4.1 | Read Authorization Header | High | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |
| FR-4.2 | Construct Configured Bearer Credential | Critical | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |
| FR-4.3 | Reject Missing or Invalid Credentials | Critical | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |
| FR-4.4 | Return Unauthorized Authentication Failure | Critical | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |
| FR-4.5 | Provide Typed Demo Account Identity | High | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |
| BR-4.1 | Only the configured demo bearer token authorizes use of the configured demo account identity. |  | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |
| BR-4.2 | An absent Authorization header is treated the same as an invalid bearer token. |  | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |
| FR-4.1 | Initialize Development Schema Before Service Availability | Critical | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |
| FR-4.2 | Honor Startup Seeding Configuration | High | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |
| FR-4.3 | Seed Through a Managed Database Session | High | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |
| FR-4.4 | Expose the Application After Startup Work | Critical | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |
| FR-4.5 | Release Database Engine Resources on Shutdown | High | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |
| BR-4.1 | Database seeding is conditional on the seed_on_startup configuration setting. |  | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |
| BR-4.2 | Development schema initialization occurs before the application enters its active lifetime. |  | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |
| FR-4.1 | Open Schema Creation Transaction | Critical | [6. Development Schema Creation](#6-development-schema-creation) |
| FR-4.2 | Create Registered Tables | Critical | [6. Development Schema Creation](#6-development-schema-creation) |
| FR-4.3 | Run Metadata Operation Through the Async Connection | High | [6. Development Schema Creation](#6-development-schema-creation) |
| FR-4.4 | Complete Schema Creation Before Returning | High | [6. Development Schema Creation](#6-development-schema-creation) |
| BR-4.1 | Schema creation shall be additive through Base.metadata.create_all and shall not perform table deletion or schema teardown. |  | [6. Development Schema Creation](#6-development-schema-creation) |
| BR-4.2 | The schema shall be derived from the persistence models registered in Base.metadata at the time create_development_schema is invoked. |  | [6. Development Schema Creation](#6-development-schema-creation) |
| FR-4.1 | Provide an Asynchronous Engine Disposal Operation | Critical | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) |
| FR-4.2 | Dispose the Shared Database Engine | Critical | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) |
| FR-4.3 | Await Connection Pool Release | High | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) |
| FR-4.4 | Preserve a No-Value Shutdown Result | Medium | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) |
| BR-4.1 | Database-engine disposal applies to the shared engine configured for the application and releases its pooled connections. |  | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) |
| FR-4.1 | Expose Health Check Endpoint | Critical | [8. Service Health Status Reporting](#8-service-health-status-reporting) |
| FR-4.2 | Return Successful HTTP Status | Critical | [8. Service Health Status Reporting](#8-service-health-status-reporting) |
| FR-4.3 | Return Liveness Status Payload | High | [8. Service Health Status Reporting](#8-service-health-status-reporting) |
| FR-4.4 | Avoid Database Dependency | High | [8. Service Health Status Reporting](#8-service-health-status-reporting) |
| FR-4.5 | Support Asynchronous Request Handling | Medium | [8. Service Health Status Reporting](#8-service-health-status-reporting) |
| BR-4.1 | A successful health check represents process liveness only and shall not represent database availability. |  | [8. Service Health Status Reporting](#8-service-health-status-reporting) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| backend_app_core_database | backend/app/core/database.py | 1 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| backend_app_main | backend/app/main.py | 1 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| backend_app_core_seed_seed_database | backend/app/core/seed.py | 17 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| backend_app_core_auth | backend/app/core/auth.py | 1 | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |
| backend_app_main_lifespan | backend/app/main.py | 17 | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |
| backend_app_core_database_create_development_schema | backend/app/core/database.py | 42 | [6. Development Schema Creation](#6-development-schema-creation) |
| backend_app_core_database_dispose_engine | backend/app/core/database.py | 48 | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) |
| backend_app_main_health | backend/app/main.py | 34 | [8. Service Health Status Reporting](#8-service-health-status-reporting) |
