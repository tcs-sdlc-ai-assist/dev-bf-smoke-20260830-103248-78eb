# Community 1

## Contents

- [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence)
- [2. Catalog Content Type Classification](#2-catalog-content-type-classification)
- [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition)
- [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation)
- [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding)
- [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup)
- [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure)
- [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning)
- [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation)
- [10. Application Client Test Provisioning](#10-application-client-test-provisioning)
- [11. Published Title Lookup](#11-published-title-lookup)
- [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing)
- [Related topics](#related-topics)
- [Slice relationships](#slice-relationships)
- [Area flow](#area-flow)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

This area owns persistence definitions and supporting workflows for published streaming catalog metadata. It establishes the declarative database foundation, supplies repeatable development catalog data, and provides isolated SQLite-backed test setup. It also supports published-title retrieval used by Community 0.

### Slice relationships

```mermaid
flowchart TD
  backend_app_core_database_base["Base"] -->|inherits| declarativebase["declarativebase"]
  backend_app_core_database_base["Base"] -->|rationale_for| backend_app_core_database_rationale_25["backend_app_core_database_rationale_25"]
  backend_app_core_database_base["Base"] -->|imports| backend_app_models_catalog["models/catalog.py"]
  backend_app_core_database_base["Base"] -->|uses| backend_app_models_catalog_contenttype["ContentType"]
  backend_app_core_database_base["Base"] -->|uses| backend_app_models_catalog_title["Title"]
  backend_app_core_database_base["Base"] -->|imports| backend_tests_conftest["conftest.py"]
  backend_app_core_seed["seed.py"] -->|imports_from| backend_app_models_catalog["models/catalog.py"]
  backend_app_core_seed["seed.py"] -->|imports| backend_app_models_catalog_contenttype["ContentType"]
  backend_app_core_seed["seed.py"] -->|imports| backend_app_models_catalog_title["Title"]
  backend_app_core_seed["seed.py"] -->|rationale_for| backend_app_core_seed_rationale_1["backend_app_core_seed_rationale_1"]
  backend_app_models_init["models/__init__.py"] -->|re_exports| backend_app_models_catalog["models/catalog.py"]
  backend_app_models_init["models/__init__.py"] -->|imports| backend_app_models_catalog_contenttype["ContentType"]
  backend_app_models_init["models/__init__.py"] -->|imports| backend_app_models_catalog_title["Title"]
  backend_app_models_init["models/__init__.py"] -->|rationale_for| backend_app_models_init_rationale_1["backend_app_models_init_rationale_1"]
  backend_app_models_catalog["models/catalog.py"] -->|contains| backend_app_models_catalog_contenttype["ContentType"]
  backend_app_models_catalog["models/catalog.py"] -->|contains| backend_app_models_catalog_title["Title"]
  backend_app_models_catalog["models/catalog.py"] -->|rationale_for| backend_app_models_catalog_rationale_1["backend_app_models_catalog_rationale_1"]
  backend_app_models_catalog["models/catalog.py"] -->|imports_from| backend_tests_conftest["conftest.py"]
  backend_app_models_catalog_contenttype["ContentType"] -->|rationale_for| backend_app_models_catalog_rationale_15["backend_app_models_catalog_rationale_15"]
  backend_app_models_catalog_contenttype["ContentType"] -->|imports| backend_tests_conftest["conftest.py"]
  backend_app_models_catalog_title["Title"] -->|rationale_for| backend_app_models_catalog_rationale_22["backend_app_models_catalog_rationale_22"]
  backend_app_models_catalog_title["Title"] -->|references| backend_app_repositories_catalog_repository_catalogrepository_get_published[".get_published#40;#41;"]
  backend_app_models_catalog_title["Title"] -->|references| backend_app_repositories_catalog_repository_catalogrepository_list_published[".list_published#40;#41;"]
  backend_app_models_catalog_title["Title"] -->|imports| backend_tests_conftest["conftest.py"]
```

### Area flow

```mermaid
flowchart TD
  backend_app_core_database_base --> backend_app_models_catalog
  backend_app_models_catalog --> backend_app_models_catalog_contenttype
  backend_app_models_catalog --> backend_app_models_catalog_title
  backend_app_core_seed --> backend_app_models_catalog
  backend_app_models_init --> backend_app_models_catalog
  backend_tests_conftest --> backend_tests_conftest_session_factory
  backend_tests_conftest_session_factory --> backend_tests_conftest_seeded_session
  backend_tests_conftest --> backend_tests_conftest_client
  backend_app_models_catalog_title --> backend_app_repositories_catalog_repository_catalogrepository_list_published
  backend_app_models_catalog_title --> backend_app_repositories_catalog_repository_catalogrepository_get_published
```

## 1. Published Title Metadata Persistence

### Business Requirement

The system shall persist complete metadata for each movie or series made available to catalog discovery, so that downstream playback capabilities in Community 0 can identify, describe, classify, and control the availability of published titles.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall assign each persisted title a UUID primary key and generate a UUID when no identifier is supplied, as defined by the title_id mapped column in backend/app/models/catalog.py:26. | Critical |
| FR-1.2 | The system shall require every title to declare a content type using the ContentType enumeration, which permits MOVIE or SERIES values, as enforced by the non-null Enum(ContentType) mapping in backend/app/models/catalog.py:27. | High |
| FR-1.3 | The system shall require a title name, synopsis, release year, maturity rating, portrait poster URL, and landscape poster URL before the title can be persisted, as defined by the non-null mapped columns in backend/app/models/catalog.py:28-33. | High |
| FR-1.4 | The system shall persist non-null collections of genres, cast members, and directors for each title using JSON storage with a PostgreSQL ARRAY(Text) variant, as defined in backend/app/models/catalog.py:35-37. | High |
| FR-1.5 | The system shall allow a title to be persisted without a trailer manifest URL while retaining the URL when it is available, as defined by the nullable trailer_manifest_url mapped column in backend/app/models/catalog.py:34. | Medium |
| FR-1.6 | The system shall record whether each title is published, shall default newly persisted titles to unpublished, and shall support efficient filtering by publication status through an index, as defined by is_published in backend/app/models/catalog.py:38. | Critical |

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Data Size | The system shall limit persisted title names to 255 characters. | backend/app/models/catalog.py:28 |
| Data Size | The system shall limit persisted maturity ratings to 16 characters. | backend/app/models/catalog.py:31 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | A title must be classified as either MOVIE or SERIES. |
| BR-1.2 | A newly created title is unpublished unless its publication status is explicitly changed. |
| BR-1.3 | Trailer manifest metadata is optional; all other defined discovery metadata is required except where explicitly nullable. |

### Process Flow

1. **Create Title Record**: The system creates a title record, generating a UUID identifier when one is not provided and assigning an unpublished status by default.
2. **Store Discovery Metadata**: The system persists the required classification, descriptive metadata, release information, maturity rating, and poster locations for the title.
3. **Store Classification and Credits**: The system persists the title's genres, cast members, and directors as collection values compatible with supported database storage.
4. **Filter by Publication Status**: The system makes the persisted publication status available for catalog discovery and playback-related capabilities in Community 0 to distinguish published from unpublished titles.

## 2. Catalog Content Type Classification

### Business Requirement

The system shall classify every catalog title as either a movie or a series so that catalog discovery and playback services can apply a consistent, persisted content classification. The classification must use the project-defined ContentType values and must be required for every stored title.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall provide MOVIE as a catalog content classification with the persisted value "MOVIE". backend/app/models/catalog.py:17 | High |
| FR-1.2 | The system shall provide SERIES as a catalog content classification with the persisted value "SERIES". backend/app/models/catalog.py:18 | High |
| FR-1.3 | The system shall represent catalog content classification through the ContentType string enumeration rather than an unrestricted free-form value. backend/app/models/catalog.py:14 | Critical |
| FR-1.4 | The system shall persist each title's content_type using the ContentType database enumeration and shall not allow the classification to be null. backend/app/models/catalog.py:26 | Critical |
| FR-1.5 | The system shall make the ContentType classification available for use by the playback capabilities documented in Community 0 through the catalog model's content_type field. backend/app/models/catalog.py:26 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | A catalog title shall be classified as either MOVIE or SERIES. |
| BR-1.2 | A catalog title shall not be stored without a content classification. |

### Process Flow

1. **Select Classification**: The catalog workflow selects the applicable ContentType value: MOVIE for a movie or SERIES for a series.
2. **Assign Title Content Type**: The workflow assigns the selected ContentType value to the title's required content_type field.
3. **Persist Enumerated Classification**: The persistence layer stores the title classification through the SQLAlchemy Enum(ContentType) mapping and does not permit a null classification.
4. **Consume Classification**: Catalog and playback workflows use the persisted content_type classification when handling a title.

## 3. Published Catalog Metadata Definition

### Business Requirement

The system shall define a durable catalog metadata record for movies and series so that catalog discovery and playback-related capabilities can identify a title, present its descriptive and promotional metadata, classify its content type, and determine whether it is published.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall classify every catalog title as either MOVIE or SERIES and shall reject a missing content type when persisting the title, using the ContentType enumeration and non-null content_type column in backend/app/models/catalog.py:17-18 and backend/app/models/catalog.py:27. | Critical |
| FR-1.2 | The system shall assign each catalog title a UUID primary key, generating a UUID by default when a title identifier is not supplied, as defined by title_id in backend/app/models/catalog.py:26. | Critical |
| FR-1.3 | The system shall require a title name, synopsis, release year, maturity rating, portrait poster URL, and landscape poster URL before a catalog title can be persisted, as defined by the non-null columns in backend/app/models/catalog.py:28-33. | High |
| FR-1.4 | The system shall persist genres, cast members, and directors as required lists and shall use PostgreSQL arrays where supported while retaining JSON storage compatibility otherwise, as defined in backend/app/models/catalog.py:35-37. | High |
| FR-1.5 | The system shall allow a catalog title to omit its trailer manifest URL while retaining the ability to persist the URL when available, as defined by the nullable trailer_manifest_url column in backend/app/models/catalog.py:34. | Medium |
| FR-1.6 | The system shall mark a newly created catalog title as unpublished by default, shall require an explicit published-state value, and shall index that state for catalog lookup, as defined by is_published in backend/app/models/catalog.py:38. | Critical |

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Data Size | The system shall limit a catalog title name to 255 characters. | backend/app/models/catalog.py:28 |
| Data Size | The system shall limit a catalog title maturity rating to 16 characters. | backend/app/models/catalog.py:31 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | A catalog title is either a movie or a series. |
| BR-1.2 | A title is unpublished unless its published state is explicitly set to true. |
| BR-1.3 | Trailer metadata is optional; all core descriptive, promotional, classification, and contributor metadata is required. |

### Process Flow

1. **Create Catalog Title Metadata**: The system receives or constructs a title record with its identifier, content type, required descriptive fields, artwork URLs, contributor lists, and optional trailer manifest URL.
2. **Validate and Persist Catalog Record**: The persistence layer validates required non-null fields and the supported content-type value, then stores the title and its JSON-compatible list metadata.
3. **Initialize Publication State**: The system initializes the title as unpublished when no publication state is supplied and maintains an indexed publication-state value for later catalog lookup.
4. **Provide Metadata to Dependent Capabilities**: The persisted title classification and title metadata are available for use by the playback-related capability in Community 0.

## 4. Shared Declarative Persistence Foundation

### Business Requirement

The system shall provide a shared declarative persistence foundation that enables application models to define database mappings consistently, provisions file-backed SQLite storage before database use, supplies asynchronous request-scoped sessions, and manages schema creation and engine disposal so that persistence-dependent capabilities can operate reliably.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall expose a shared SQLAlchemy declarative base through which persistence models define metadata and database mappings, as established by the Base declaration in backend/app/core/database.py:24. | Critical |
| FR-1.2 | The system shall create the parent directory for a configured file-backed SQLite database before initializing the database engine, while excluding in-memory SQLite databases from directory creation, as implemented in backend/app/core/database.py:19-21 and invoked in backend/app/core/database.py:28. | High |
| FR-1.3 | The system shall create an asynchronous SQLAlchemy engine using the resolved database URL and shall disable SQLite same-thread checking only when the configured URL begins with "sqlite", as configured in backend/app/core/database.py:29-32. | Critical |
| FR-1.4 | The system shall provide asynchronous database sessions from the configured session factory and shall close each yielded session when request processing leaves the session context, as implemented in backend/app/core/database.py:36-39. | Critical |
| FR-1.5 | The system shall configure the asynchronous session factory with expire_on_commit disabled so that entity attributes remain available after a successful commit within the session lifecycle, as configured in backend/app/core/database.py:33. | High |
| FR-1.6 | The system shall create database tables from the shared declarative metadata within an asynchronous engine transaction when development schema initialization is requested, as implemented in backend/app/core/database.py:42-45. | High |
| FR-1.7 | The system shall dispose the asynchronous database engine when database resources are released so that pooled connections are closed, as implemented in backend/app/core/database.py:48-50. | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | Parent-directory creation applies only to file-backed SQLite URLs; SQLite in-memory databases shall not cause filesystem directory creation. |
| BR-1.2 | Schema creation shall use metadata registered through the shared declarative persistence foundation. |

### Process Flow

1. **Resolve database configuration**: The persistence foundation reads the resolved database URL from application settings and inspects it before engine initialization.
2. **Prepare SQLite filesystem storage**: When the configured URL identifies a file-backed SQLite database, the system creates the database file's parent directory if it does not already exist.
3. **Initialize asynchronous persistence resources**: The system creates the asynchronous engine and session factory, with SQLite-specific connection arguments applied only to SQLite URLs.
4. **Serve a database session**: A request obtains an asynchronous session from the session factory, uses it for persistence work, and exits the asynchronous context so that the session is closed.
5. **Initialize or release persistence infrastructure**: Development initialization creates tables from declarative metadata, while shutdown disposes the engine and releases pooled database connections.

## 5. Idempotent Development Catalog Seeding

### Business Requirement

The system shall initialize a credible development account, profiles, subscription, and catalog only when the corresponding records are absent, so that development environments are usable without overwriting an existing catalog. The seeding workflow shall preserve pre-existing catalog records while committing any newly created demonstration account data.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall parse the configured demonstration account identifier and create the demonstration account only when no Account exists for that identifier. backend/app/core/seed.py:23-25 | High |
| FR-1.2 | The system shall attach an active STANDARD subscription to a newly created demonstration account, with a current period ending 30 days after its start and a maximum of two concurrent streams at 1080p. backend/app/core/seed.py:26 | High |
| FR-1.3 | The system shall create configured demonstration adult and kids profiles for a newly created account, including the specified profile identifiers, maturity ceilings, and kids-profile designation. backend/app/core/seed.py:27-30 | High |
| FR-1.4 | The system shall query for an existing Title before adding sample titles and shall commit pending account changes then return without inserting catalog records when any Title already exists. backend/app/core/seed.py:32-35 | Critical |
| FR-1.5 | The system shall add the defined movie and series sample titles, including published titles and the unpublished Archive 19 title, when no existing Title is found. backend/app/core/seed.py:36-42 | High |
| FR-1.6 | The system shall commit the session after adding the sample title collection so that seeded records are persisted. backend/app/core/seed.py:43 | Critical |
| FR-1.7 | The system shall roll back the session and log a warning when catalog seeding encounters an OSError or ValueError. backend/app/core/seed.py:44-46 | High |

### Security Gaps & Considerations (Identified in Code)

- **Predictable pre-verified demonstration account credential** (FR-1.1): The seed workflow creates a pre-verified demonstration account with a static password_hash value of "demo-token-authenticated". No environment restriction or credential replacement is visible in the excerpt; if this workflow is run outside an isolated development environment, the predictable account material could be used to target that account. (`backend/app/core/seed.py:25`)

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Concurrency | The seeded STANDARD subscription shall set max_concurrent_streams to 2. | backend/app/core/seed.py:26 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | Sample titles shall not be inserted when any catalog title already exists. |
| BR-1.2 | The seeded demonstration account shall receive one adult profile with a TV-MA ceiling and one kids profile with a PG ceiling. |
| BR-1.3 | Archive 19 shall remain unpublished in the seeded catalog. |

### Process Flow

1. **Resolve the demonstration account**: The workflow converts the configured demonstration account identifier to a UUID and looks up the corresponding Account.
2. **Create missing account records**: When the configured account is absent, the workflow creates the account, attaches an active STANDARD subscription, creates adult and kids profiles, and adds the account to the session.
3. **Check for catalog preservation**: The workflow queries for one existing Title. If one exists, it commits pending account changes and stops without adding sample catalog titles.
4. **Insert and commit sample titles**: When no Title exists, the workflow adds the defined sample movies and series, including unpublished Archive 19, and commits the session.
5. **Recover handled seed failures**: When an OSError or ValueError occurs, the workflow rolls back the session and records a warning that catalog seeding was skipped.

## 6. File-Backed SQLite Application Test Setup

### Business Requirement

The system shall provide isolated asynchronous application-test setup that defaults to a file-backed SQLite catalog database while allowing an explicitly configured test database, creates the required schema, supplies representative published and unpublished catalog records, and routes in-process HTTP requests through that test database so that application behavior can be verified without using the runtime database.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall use the TEST_DATABASE_URL environment variable when explicitly configured and shall otherwise create a file-backed SQLite database named catalog-test.db in the pytest temporary directory. backend/tests/conftest.py:23 | Critical |
| FR-1.2 | The system shall create all tables defined by the application metadata before yielding the asynchronous session factory to tests. backend/tests/conftest.py:25-27 | Critical |
| FR-1.3 | The system shall provide an async_sessionmaker for AsyncSession instances with expire_on_commit set to false so committed seeded records remain available to test workflows. backend/tests/conftest.py:27 | High |
| FR-1.4 | The system shall seed two published catalog titles, Amber Tide and Brass Sky, and one unpublished catalog title, Closed Room, before yielding the seeded session. backend/tests/conftest.py:39-45 | High |
| FR-1.5 | The system shall override the application's get_session dependency with a session produced by the test session factory before yielding the in-process AsyncClient. backend/tests/conftest.py:51-56 | Critical |
| FR-1.6 | The system shall delete rows from all metadata tables in reverse table order after use and shall dispose of the asynchronous database engine. backend/tests/conftest.py:29-32 | High |
| FR-1.7 | The system shall clear application dependency overrides after the HTTP test client completes so later tests do not retain the test-session override. backend/tests/conftest.py:56-58 | High |

### Security Gaps & Considerations (Identified in Code)

- **Configured Test Database Can Be Destructively Cleared** (FR-1.1, FR-1.6): The fixture accepts any TEST_DATABASE_URL without validating that it targets an isolated test database, then deletes all rows from every table in the application metadata during teardown. A mistakenly configured shared database URL could therefore result in destructive data deletion. backend/tests/conftest.py:23, backend/tests/conftest.py:29-31 (`backend/tests/conftest.py:23`)

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | The seeded catalog dataset shall include both published and unpublished titles so tests can distinguish catalog visibility behavior. |
| BR-1.2 | The default test database shall be scoped to the pytest temporary directory when TEST_DATABASE_URL is not configured. |

### Process Flow

1. **Resolve the test database target**: The session-factory fixture reads TEST_DATABASE_URL and otherwise derives a SQLite catalog-test.db location from the pytest temporary directory.
2. **Initialize schema and session factory**: The fixture creates an asynchronous engine, creates application metadata tables, and yields an asynchronous session factory.
3. **Seed catalog scenarios**: The seeded-session fixture opens a session, persists published and unpublished Title records, commits them, and yields the session.
4. **Execute application requests**: The client fixture overrides get_session, creates an AsyncClient using ASGITransport for the application, and yields the client for in-process HTTP testing.
5. **Restore clean test state**: After use, the client fixture clears dependency overrides, and the session-factory fixture deletes table rows and disposes of the engine.

## 7. Catalog Persistence Model Exposure

### Business Requirement

The system shall provide a single public persistence-model import surface for account and catalog concepts so that application code can access supported model types consistently without importing individual model modules directly.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall expose the Account persistence model through the models package by importing Account from the account model module at backend/app/models/__init__.py:3. | High |
| FR-1.2 | The system shall expose Profile, Subscription, SubscriptionStatus, and SubscriptionTier through the models package by importing them from the account model module at backend/app/models/__init__.py:3. | High |
| FR-1.3 | The system shall expose ContentType and Title through the models package by importing them from the catalog model module at backend/app/models/__init__.py:4, supporting catalog use by Community 0. | High |
| FR-1.4 | The system shall restrict the package's declared public model interface to Account, ContentType, Profile, Subscription, SubscriptionStatus, SubscriptionTier, and Title through the __all__ declaration at backend/app/models/__init__.py:6. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | Only the model names listed in the __all__ declaration are part of the declared public interface of the models package. |
| BR-1.2 | Account-related persistence concepts and catalog-related persistence concepts shall be available from the same models package interface. |

### Process Flow

1. **Load the Models Package**: When application code loads the models package, the package initialization module is evaluated.
2. **Import Account Persistence Types**: The package imports Account, Profile, Subscription, SubscriptionStatus, and SubscriptionTier from the account model module at backend/app/models/__init__.py:3.
3. **Import Catalog Persistence Types**: The package imports ContentType and Title from the catalog model module at backend/app/models/__init__.py:4.
4. **Publish the Public Interface**: The package declares the supported exported model names in __all__ at backend/app/models/__init__.py:6 for consumers that use the package-level interface.

## 8. Asynchronous Test Session Factory Provisioning

### Business Requirement

The system shall provision an asynchronous database session factory for integration tests so that tests execute against an isolated, schema-ready database, use a temporary file-backed SQLite database by default, and can use an explicitly configured test database when required. The fixture shall remove persisted test records and dispose database resources after use to prevent state leakage between test runs.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall use the TEST_DATABASE_URL environment variable when it is set and shall otherwise construct a SQLite URL targeting catalog-test.db within the pytest temporary directory. backend/tests/conftest.py:23 | High |
| FR-1.2 | The system shall create an asynchronous SQLAlchemy engine from the selected test database URL. backend/tests/conftest.py:24 | High |
| FR-1.3 | The system shall create all tables defined by Base.metadata before yielding the test session factory so that tests can use the application persistence schema. backend/tests/conftest.py:25-26 | Critical |
| FR-1.4 | The system shall yield an async_sessionmaker configured with the created engine and expire_on_commit set to False so that committed entities remain available to test code. backend/tests/conftest.py:27-28 | High |
| FR-1.5 | The system shall delete records from every table in Base.metadata.sorted_tables in reverse table order after fixture use, preserving referential cleanup order. backend/tests/conftest.py:29-31 | Critical |
| FR-1.6 | The system shall dispose the asynchronous engine after cleanup to release database connections and associated resources. backend/tests/conftest.py:32 | High |

### Security Gaps & Considerations (Identified in Code)

- **Configured Database May Receive Destructive Test Cleanup** (FR-1.1, FR-1.5): The fixture accepts TEST_DATABASE_URL without validating that it identifies an isolated test database, then deletes records from every application table during teardown. A mistakenly configured URL can therefore cause destructive deletion in the selected database. (`backend/tests/conftest.py:23-31`)

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | When TEST_DATABASE_URL is absent, tests use a SQLite database file named catalog-test.db in the pytest temporary directory. |
| BR-1.2 | Schema creation occurs before the session factory is made available, and table cleanup occurs before the engine is disposed. |

### Process Flow

1. **Resolve Test Database Location**: The fixture reads TEST_DATABASE_URL and selects that value when present; otherwise it derives a temporary SQLite database location from tmp_path. backend/tests/conftest.py:23
2. **Initialize Database Schema**: The fixture creates an asynchronous engine, opens an engine transaction context, and creates the tables registered in Base.metadata. backend/tests/conftest.py:24-26
3. **Provide Test Session Factory**: The fixture constructs and yields an async_sessionmaker whose sessions retain committed entity state. backend/tests/conftest.py:27-28
4. **Remove Test State**: After the consumer completes, the fixture opens a cleanup transaction and deletes records from registered tables in reverse sorted-table order. backend/tests/conftest.py:29-31
5. **Dispose Test Engine**: The fixture disposes the asynchronous engine after cleanup completes. backend/tests/conftest.py:32

## 9. Seeded Catalog Test Session Preparation

### Business Requirement

The system shall provide an isolated asynchronous catalog test session populated with a deterministic mix of published and unpublished titles so that catalog and playback tests can verify visibility, filtering, and access behavior against realistic persisted records without relying on external catalog data.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall open an asynchronous database session from the supplied session factory and make that session available to the test for the fixture lifetime. Cite: backend/tests/conftest.py:38. | Critical |
| FR-1.2 | The system shall persist a published MOVIE title named "Amber Tide" with its catalog metadata, including release year, maturity rating, artwork URLs, genres, cast members, and directors. Cite: backend/tests/conftest.py:40. | High |
| FR-1.3 | The system shall persist a published SERIES title named "Brass Sky" with its catalog metadata so tests can distinguish series content from movie content. Cite: backend/tests/conftest.py:41. | High |
| FR-1.4 | The system shall persist an unpublished MOVIE title named "Closed Room" so tests can verify that unpublished catalog records are handled separately from published records. Cite: backend/tests/conftest.py:42. | Critical |
| FR-1.5 | The system shall commit all seeded catalog records before yielding the session so that subsequent test operations and sessions can read the prepared catalog state. Cite: backend/tests/conftest.py:44. | Critical |
| FR-1.6 | The system shall yield the committed asynchronous session to dependent tests after the complete published and unpublished catalog dataset has been prepared. Cite: backend/tests/conftest.py:45. | High |

### Security Gaps & Considerations (Identified in Code)

- **Configured Test Database Can Be Destructively Cleared** (FR-1.1, FR-1.5): The fixture accepts TEST_DATABASE_URL without verifying that it identifies an isolated test database. The associated setup creates application tables and teardown deletes every table in Base.metadata.sorted_tables, so a misconfigured environment variable can cause destructive deletion in the configured database. (`backend/tests/conftest.py:23`)

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | The seeded dataset must contain two published titles: the MOVIE "Amber Tide" and the SERIES "Brass Sky". |
| BR-1.2 | The seeded dataset must contain the MOVIE "Closed Room" with is_published set to false. |
| BR-1.3 | All seeded records must be committed before the fixture provides the session to a test. |

### Process Flow

1. **Acquire Test Session**: The fixture receives the asynchronous session factory and opens a session for catalog test preparation.
2. **Create Catalog Scenarios**: The fixture adds published movie and series records together with an unpublished movie record, providing distinct content-type and publication-state scenarios.
3. **Persist Seeded Records**: The fixture commits the added Title records so the prepared catalog state is durable and observable by test operations.
4. **Provide Session to Test**: The fixture yields the committed asynchronous session for use by the dependent test and closes the session context after fixture use.

## 10. Application Client Test Provisioning

### Business Requirement

The system shall provision an asynchronous HTTP test client that exercises the application with an isolated temporary catalog database containing representative published and unpublished titles. This capability ensures that API behavior can be validated through the application interface without using production data or the application’s normal session dependency.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall replace the application's get_session dependency with an asynchronous override that creates sessions from the test session factory so that HTTP requests use the temporary catalog database. backend/tests/conftest.py:55 | Critical |
| FR-1.2 | The system shall create an AsyncClient using ASGITransport for the application so that tests send requests directly to the ASGI application without requiring an external HTTP server. backend/tests/conftest.py:56 | Critical |
| FR-1.3 | The system shall configure the asynchronous test client with the base URL http://test so that requests have a deterministic in-process target. backend/tests/conftest.py:56 | High |
| FR-1.4 | The system shall yield the configured AsyncClient to consuming tests only after the test database session dependency has been overridden. backend/tests/conftest.py:53 | Critical |
| FR-1.5 | The system shall clear application dependency overrides after the test client lifecycle completes so that subsequent tests do not retain the temporary session configuration. backend/tests/conftest.py:58 | High |
| FR-1.6 | The system shall require the seeded_session fixture when provisioning the client so that requests execute against catalog data containing both published and unpublished titles, supporting playback-related validation in Community 0. backend/tests/conftest.py:49 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | The test client shall use the temporary catalog database supplied by the session factory rather than the application's normal session provider. |
| BR-1.2 | The test fixture shall remove dependency overrides after client use to preserve isolation between tests. |

### Process Flow

1. **Receive Test Database Dependencies**: The fixture receives the asynchronous session factory and the seeded session fixture, ensuring that temporary catalog records have been committed before the client is used.
2. **Create Override Session Provider**: The fixture defines an asynchronous session provider that opens a session from the test session factory and yields it for application dependency resolution.
3. **Install the Application Override**: The fixture assigns the override provider to the application's get_session dependency so that application requests resolve database sessions from the temporary test database.
4. **Run Requests Through the ASGI Client**: The fixture opens an AsyncClient backed by ASGITransport, yields it to the test, and enables in-process HTTP requests against the application.
5. **Restore Application Dependency State**: After the client context completes, the fixture clears dependency overrides so later tests use their own configured dependencies.

## 11. Published Title Lookup

### Business Requirement

The system shall retrieve a catalog title only when the supplied public title identifier is a valid UUID and the matching persisted title is published, so consumers receive only catalog content authorized for public availability.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall accept a public title identifier as a string input for published-title lookup, as defined by `get_published(self, title_id: str)` in backend/app/repositories/catalog_repository.py:36. | High |
| FR-1.2 | The system shall parse the supplied title identifier as a UUID before querying the catalog store by executing `UUID(title_id)` in backend/app/repositories/catalog_repository.py:42. | Critical |
| FR-1.3 | The system shall return no title when the supplied identifier cannot be parsed as a UUID, as enforced by the `except ValueError: return None` handling in backend/app/repositories/catalog_repository.py:43-44. | High |
| FR-1.4 | The system shall query for a title whose persisted `title_id` equals the parsed UUID identifier, as specified by `Title.title_id == parsed_title_id` in backend/app/repositories/catalog_repository.py:46. | Critical |
| FR-1.5 | The system shall return a matching title only when its publication status is true, as required by `Title.is_published.is_(True)` in backend/app/repositories/catalog_repository.py:46. | Critical |
| FR-1.6 | The system shall execute the filtered lookup through the asynchronous session scalar operation and return either one `Title` or no result, as implemented by `await self._session.scalar(...)` in backend/app/repositories/catalog_repository.py:45-47. | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | A title identifier that is not a valid UUID is treated as not found. |
| BR-1.2 | An unpublished title is treated as not found even when its public title identifier matches. |

### Process Flow

1. **Receive Title Identifier**: The lookup receives the public title identifier as a string.
2. **Parse Identifier**: The system attempts to convert the supplied string into a UUID; invalid values immediately produce no result.
3. **Filter Catalog Record**: The system queries the catalog store for a record with the parsed title identifier and a true published status.
4. **Return Lookup Result**: The system returns the single matching published title when present; otherwise, it returns no result.

## 12. Paginated Published Catalog Listing

### Business Requirement

The system shall provide a paginated catalog listing containing only published titles and a total count of all published titles, so consumers can present browseable catalog pages while accurately representing the available published inventory.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall include only titles whose publication status is true when producing a catalog listing. backend/app/repositories/catalog_repository.py:28 | Critical |
| FR-1.2 | The system shall calculate the total count using the same published-title criterion used for the returned listing. backend/app/repositories/catalog_repository.py:29 | High |
| FR-1.3 | The system shall order published titles by ascending title name before applying pagination, so catalog consumers receive name-ordered results. backend/app/repositories/catalog_repository.py:31 | High |
| FR-1.4 | The system shall limit the returned published-title records to the supplied limit and skip the supplied offset. backend/app/repositories/catalog_repository.py:31 | High |
| FR-1.5 | The system shall return zero as the total count when the count query produces no scalar value. backend/app/repositories/catalog_repository.py:33 | Medium |
| FR-1.6 | The system shall return the paginated list of published Title records together with the total published-title count. backend/app/repositories/catalog_repository.py:33 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | Unpublished titles shall not contribute either to the returned page or to the reported total. |
| BR-1.2 | The total represents all matching published titles, not only the titles included in the requested page. |

### Process Flow

1. **Establish Published-Title Criterion**: The repository creates a criterion that selects titles marked as published.
2. **Count Matching Titles**: The repository queries the catalog store for the number of titles matching the published-title criterion.
3. **Fetch Ordered Page**: The repository retrieves matching Title records ordered by ascending name, then applies the supplied limit and offset.
4. **Return Listing Result**: The repository materializes the retrieved records as a list and returns that list with the total count, using zero when no count scalar is available.

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 0 | imports_from | backend_app_models_catalog | backend_tests_test_playback_additional | backend/app/models/catalog.py:1 |
| Community 0 | imports | backend_app_models_catalog_contenttype | backend_tests_test_playback_additional | backend/app/models/catalog.py:14 |
| Community 0 | imports | backend_app_models_catalog_title | backend_tests_test_playback_additional | backend/app/models/catalog.py:21 |
| Community 0 | uses | backend_app_models_catalog_contenttype | backend_app_services_playback_service_playbackservice | backend/app/models/catalog.py:14 |
| Community 0 | uses | backend_app_models_catalog_title | backend_app_services_playback_service_playbackservice | backend/app/models/catalog.py:21 |
| Community 0 | imports_from | backend_app_models_catalog | backend_tests_test_playback_service | backend/app/models/catalog.py:1 |
| Community 0 | imports | backend_app_models_catalog_contenttype | backend_tests_test_playback_service | backend/app/models/catalog.py:14 |
| Community 0 | imports | backend_app_models_catalog_title | backend_tests_test_playback_service | backend/app/models/catalog.py:21 |
| Community 0 | imports_from | backend_app_models_catalog | backend_app_services_playback_service | backend/app/models/catalog.py:1 |
| Community 0 | imports | backend_app_models_catalog_contenttype | backend_app_services_playback_service | backend/app/models/catalog.py:14 |
| Community 0 | imports | backend_app_models_catalog_title | backend_app_services_playback_service | backend/app/models/catalog.py:21 |
| Community 0 | uses | backend_app_models_catalog_contenttype | backend_app_services_playback_service_playbackdomainerror | backend/app/models/catalog.py:14 |
| Community 0 | uses | backend_app_models_catalog_title | backend_app_services_playback_service_playbackdomainerror | backend/app/models/catalog.py:21 |
| Community 0 | imports_from | backend_app_models_catalog | backend_tests_test_playback_initialize_api | backend/app/models/catalog.py:1 |
| Community 0 | imports | backend_app_models_catalog_contenttype | backend_tests_test_playback_initialize_api | backend/app/models/catalog.py:14 |
| Community 0 | imports | backend_app_models_catalog_title | backend_tests_test_playback_initialize_api | backend/app/models/catalog.py:21 |
| Community 0 | uses | backend_app_core_database_base | backend_app_models_account_profile | backend/app/core/database.py:24 |
| Community 0 | imports | backend_app_core_seed | backend_app_models_account_profile | backend/app/core/seed.py:1 |
| Community 0 | imports | backend_app_models_init | backend_app_models_account_profile | backend/app/models/__init__.py:1 |
| Community 0 | uses | backend_app_core_database_base | backend_app_models_account_subscription | backend/app/core/database.py:24 |

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-1.1 | Assign a Persistent Title Identifier | Critical | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| FR-1.2 | Classify Each Title by Content Type | High | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| FR-1.3 | Persist Required Discovery Metadata | High | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| FR-1.4 | Store Catalog Credits and Genres | High | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| FR-1.5 | Support Optional Trailer Metadata | Medium | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| FR-1.6 | Control Publication Availability | Critical | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| BR-1.1 | A title must be classified as either MOVIE or SERIES. |  | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| BR-1.2 | A newly created title is unpublished unless its publication status is explicitly changed. |  | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| BR-1.3 | Trailer manifest metadata is optional; all other defined discovery metadata is required except where explicitly nullable. |  | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| FR-1.1 | Provide movie classification | High | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |
| FR-1.2 | Provide series classification | High | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |
| FR-1.3 | Use the defined content-type enumeration | Critical | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |
| FR-1.4 | Persist a required title classification | Critical | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |
| FR-1.5 | Support playback classification consumption | High | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |
| BR-1.1 | A catalog title shall be classified as either MOVIE or SERIES. |  | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |
| BR-1.2 | A catalog title shall not be stored without a content classification. |  | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |
| FR-1.1 | Classify Catalog Titles | Critical | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| FR-1.2 | Assign Persistent Title Identifiers | Critical | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| FR-1.3 | Persist Required Discovery Metadata | High | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| FR-1.4 | Store Title Credits and Genres | High | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| FR-1.5 | Support Optional Trailer Metadata | Medium | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| FR-1.6 | Default Titles to Unpublished | Critical | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| BR-1.1 | A catalog title is either a movie or a series. |  | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| BR-1.2 | A title is unpublished unless its published state is explicitly set to true. |  | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| BR-1.3 | Trailer metadata is optional; all core descriptive, promotional, classification, and contributor metadata is required. |  | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| FR-1.1 | Provide a shared declarative model base | Critical | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| FR-1.2 | Prepare file-backed SQLite storage | High | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| FR-1.3 | Configure the asynchronous database engine | Critical | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| FR-1.4 | Provide request-scoped asynchronous sessions | Critical | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| FR-1.5 | Preserve committed entity state in sessions | High | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| FR-1.6 | Create development schema from registered metadata | High | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| FR-1.7 | Release database resources on shutdown | High | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| BR-1.1 | Parent-directory creation applies only to file-backed SQLite URLs; SQLite in-memory databases shall not cause filesystem directory creation. |  | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| BR-1.2 | Schema creation shall use metadata registered through the shared declarative persistence foundation. |  | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| FR-1.1 | Create the demonstration account only when absent | High | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| FR-1.2 | Provision an active standard subscription | High | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| FR-1.3 | Provision adult and kids profiles | High | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| FR-1.4 | Preserve an existing catalog | Critical | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| FR-1.5 | Seed the development title collection | High | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| FR-1.6 | Commit successful seed changes | Critical | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| FR-1.7 | Roll back handled seed failures | High | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| BR-1.1 | Sample titles shall not be inserted when any catalog title already exists. |  | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| BR-1.2 | The seeded demonstration account shall receive one adult profile with a TV-MA ceiling and one kids profile with a PG ceiling. |  | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| BR-1.3 | Archive 19 shall remain unpublished in the seeded catalog. |  | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| FR-1.1 | Select an isolated test database | Critical | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| FR-1.2 | Create the application schema | Critical | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| FR-1.3 | Provide non-expiring asynchronous sessions | High | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| FR-1.4 | Seed catalog visibility scenarios | High | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| FR-1.5 | Route application requests to the test database | Critical | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| FR-1.6 | Clean up test database state | High | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| FR-1.7 | Remove dependency overrides | High | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| BR-1.1 | The seeded catalog dataset shall include both published and unpublished titles so tests can distinguish catalog visibility behavior. |  | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| BR-1.2 | The default test database shall be scoped to the pytest temporary directory when TEST_DATABASE_URL is not configured. |  | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| FR-1.1 | Expose Account Model | High | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |
| FR-1.2 | Expose Account Profile and Subscription Models | High | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |
| FR-1.3 | Expose Catalog Classification Models | High | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |
| FR-1.4 | Define the Supported Public Model Interface | Medium | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |
| BR-1.1 | Only the model names listed in the __all__ declaration are part of the declared public interface of the models package. |  | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |
| BR-1.2 | Account-related persistence concepts and catalog-related persistence concepts shall be available from the same models package interface. |  | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |
| FR-1.1 | Select Test Database URL | High | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| FR-1.2 | Create Asynchronous Database Engine | High | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| FR-1.3 | Initialize Application Schema | Critical | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| FR-1.4 | Provide Non-Expiring Async Sessions | High | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| FR-1.5 | Clean Persisted Test Records | Critical | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| FR-1.6 | Release Database Resources | High | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| BR-1.1 | When TEST_DATABASE_URL is absent, tests use a SQLite database file named catalog-test.db in the pytest temporary directory. |  | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| BR-1.2 | Schema creation occurs before the session factory is made available, and table cleanup occurs before the engine is disposed. |  | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| FR-1.1 | Open an Asynchronous Test Session | Critical | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| FR-1.2 | Seed Published Movie Catalog Data | High | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| FR-1.3 | Seed Published Series Catalog Data | High | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| FR-1.4 | Seed Unpublished Catalog Data | Critical | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| FR-1.5 | Commit Seed Records Before Test Use | Critical | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| FR-1.6 | Expose the Prepared Session | High | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| BR-1.1 | The seeded dataset must contain two published titles: the MOVIE "Amber Tide" and the SERIES "Brass Sky". |  | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| BR-1.2 | The seeded dataset must contain the MOVIE "Closed Room" with is_published set to false. |  | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| BR-1.3 | All seeded records must be committed before the fixture provides the session to a test. |  | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| FR-1.1 | Override Application Session Dependency | Critical | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| FR-1.2 | Provide Asynchronous Application Transport | Critical | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| FR-1.3 | Use a Stable Test Base URL | High | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| FR-1.4 | Expose the Client for Test Execution | Critical | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| FR-1.5 | Clear Dependency Overrides After Client Use | High | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| FR-1.6 | Test Against Seeded Catalog Records | High | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| BR-1.1 | The test client shall use the temporary catalog database supplied by the session factory rather than the application's normal session provider. |  | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| BR-1.2 | The test fixture shall remove dependency overrides after client use to preserve isolation between tests. |  | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| FR-1.1 | Accept Public Title Identifier | High | [11. Published Title Lookup](#11-published-title-lookup) |
| FR-1.2 | Validate UUID Identifier Format | Critical | [11. Published Title Lookup](#11-published-title-lookup) |
| FR-1.3 | Reject Invalid Identifiers Without Querying | High | [11. Published Title Lookup](#11-published-title-lookup) |
| FR-1.4 | Match the Persisted Public Identifier | Critical | [11. Published Title Lookup](#11-published-title-lookup) |
| FR-1.5 | Restrict Lookup to Published Titles | Critical | [11. Published Title Lookup](#11-published-title-lookup) |
| FR-1.6 | Return a Single Matching Title or No Result | High | [11. Published Title Lookup](#11-published-title-lookup) |
| BR-1.1 | A title identifier that is not a valid UUID is treated as not found. |  | [11. Published Title Lookup](#11-published-title-lookup) |
| BR-1.2 | An unpublished title is treated as not found even when its public title identifier matches. |  | [11. Published Title Lookup](#11-published-title-lookup) |
| FR-1.1 | Restrict Listing to Published Titles | Critical | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |
| FR-1.2 | Return Total Published Title Count | High | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |
| FR-1.3 | Sort Titles by Name | High | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |
| FR-1.4 | Apply Requested Page Bounds | High | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |
| FR-1.5 | Return a Zero Count When No Titles Match | Medium | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |
| FR-1.6 | Return Records and Count Together | High | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |
| BR-1.1 | Unpublished titles shall not contribute either to the returned page or to the reported total. |  | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |
| BR-1.2 | The total represents all matching published titles, not only the titles included in the requested page. |  | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| backend_app_models_catalog_title | backend/app/models/catalog.py | 21 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| backend_app_models_catalog_contenttype | backend/app/models/catalog.py | 14 | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |
| backend_app_models_catalog | backend/app/models/catalog.py | 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| backend_app_core_database_base | backend/app/core/database.py | 24 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| backend_app_core_seed | backend/app/core/seed.py | 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| backend_tests_conftest | backend/tests/conftest.py | 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| backend_app_models_init | backend/app/models/__init__.py | 1 | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |
| backend_tests_conftest_session_factory | backend/tests/conftest.py | 17 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| backend_tests_conftest_seeded_session | backend/tests/conftest.py | 36 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| backend_tests_conftest_client | backend/tests/conftest.py | 49 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| backend_app_repositories_catalog_repository_catalogrepository_get_published | backend/app/repositories/catalog_repository.py | 36 | [11. Published Title Lookup](#11-published-title-lookup) |
| backend_app_repositories_catalog_repository_catalogrepository_list_published | backend/app/repositories/catalog_repository.py | 22 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |
