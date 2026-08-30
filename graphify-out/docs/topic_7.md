# Community 7

## Contents

- [1. Environment-Based Application Settings](#1-environment-based-application-settings)
- [2. Application Configuration Loading](#2-application-configuration-loading)
- [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage)
- [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation)
- [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure)
- [6. CORS Origin List Normalization](#6-cors-origin-list-normalization)
- [Related topics](#related-topics)
- [Slice relationships](#slice-relationships)
- [Area flow](#area-flow)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

This area owns application configuration loading, environment-derived settings, database URL resolution, and CORS origin normalization. It also exposes core configuration resources for consumers and prepares filesystem paths required by SQLite database URLs. These capabilities provide consistent startup configuration to the application areas documented in Community 0, Community 1, and Community 4.

### Slice relationships

```mermaid
flowchart TD
  backend_app_core_init["core/__init__.py"] -->|re_exports| backend_app_core_config["config.py"]
  backend_app_core_init["core/__init__.py"] -->|imports| backend_app_core_config_settings["Settings"]
  backend_app_core_init["core/__init__.py"] -->|rationale_for| backend_app_core_init_rationale_1["backend_app_core_init_rationale_1"]
  backend_app_core_config["config.py"] -->|contains| backend_app_core_config_settings["Settings"]
  backend_app_core_config["config.py"] -->|rationale_for| backend_app_core_config_rationale_1["backend_app_core_config_rationale_1"]
  backend_app_core_config_settings["Settings"] -->|rationale_for| backend_app_core_config_rationale_9["backend_app_core_config_rationale_9"]
  backend_app_core_config_settings["Settings"] -->|method| backend_app_core_config_settings_cors_origin_list[".cors_origin_list#40;#41;"]
  backend_app_core_config_settings["Settings"] -->|method| backend_app_core_config_settings_resolved_database_url[".resolved_database_url#40;#41;"]
  backend_app_core_config_settings["Settings"] -->|inherits| basesettings["basesettings"]
  backend_app_core_config_settings_resolved_database_url[".resolved_database_url#40;#41;"] -->|calls| path["path"]
  backend_app_core_database_prepare_sqlite_path["_prepare_sqlite_path#40;#41;"] -->|calls| path["path"]
  backend_app_core_database_prepare_sqlite_path["_prepare_sqlite_path#40;#41;"] -->|rationale_for| backend_app_core_database_rationale_14["backend_app_core_database_rationale_14"]
```

### Area flow

```mermaid
flowchart TD
  backend_app_core_init --> backend_app_core_config
  backend_app_core_init --> backend_app_core_config_settings
  backend_app_core_config --> backend_app_core_config_settings
  backend_app_core_config_settings --> backend_app_core_config_settings_resolved_database_url
  backend_app_core_config_settings --> backend_app_core_config_settings_cors_origin_list
```

## 1. Environment-Based Application Settings

### Business Requirement

The system shall load runtime configuration for the catalog service from environment-backed settings so that deployments can supply infrastructure, access, media, and session values without source changes, while providing local development defaults where configuration is absent. The system shall derive a usable database location and normalized CORS origins so dependent application areas, including Community 0 and Community 4, receive consistent runtime settings.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-7.1 | The system shall load settings through Pydantic settings support, read values from a .env file, and ignore unrecognized configuration entries as configured in backend/app/core/config.py:24. | Critical |
| FR-7.2 | The system shall provide defaults for CORS origins, startup seeding, service port, demonstration access values, media endpoints, manifest signing, DRM licensing, and session lifetime when corresponding environment values are not supplied, as defined in backend/app/core/config.py:12-22. | High |
| FR-7.3 | The system shall return the configured database URL when database_url is set, as implemented by the configured-value branch in backend/app/core/config.py:29-30. | Critical |
| FR-7.4 | The system shall construct a local file-backed SQLite URL under .runtime/catalog.db when no database URL is configured, as implemented in backend/app/core/config.py:31-32. | High |
| FR-7.5 | The system shall split the configured comma-separated CORS origins into a list, trim whitespace from each origin, and omit empty entries, as implemented in backend/app/core/config.py:37. | High |
| FR-7.6 | The system shall instantiate a shared Settings object for application consumers so that runtime configuration is available through a consistent settings instance, as implemented in backend/app/core/config.py:40. | Medium |

### Security Gaps & Considerations (Identified in Code)

- **Predictable Default Demonstration Access Token** (FR-7.2): The configuration provides a literal default demonstration access token. If an environment does not override this value, callers can rely on a source-visible token value for access behavior that consumes this setting. (`backend/app/core/config.py:15`)
- **Source-Visible Default Manifest Signing Secret** (FR-7.2): The configuration provides a literal default manifest signing secret. If this value is used outside development without an environment override, signed manifests can be produced or validated with a source-visible secret. (`backend/app/core/config.py:20`)

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Session Lifetime | The system shall support a configurable session lifetime expressed in seconds, with a default of 15 seconds. | backend/app/core/config.py:22 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-7.1 | A configured database URL takes precedence over the local SQLite fallback. |
| BR-7.2 | Blank CORS origin segments shall not appear in the resolved CORS origin list. |
| BR-7.3 | When no database URL is configured, the local database file shall be located at .runtime/catalog.db relative to the application source hierarchy. |

### Process Flow

1. **Initialize Runtime Settings**: At application configuration initialization, the system creates the shared Settings instance and loads available environment-backed values, including values from .env.
2. **Resolve Database Location**: When a consumer requests the resolved database URL, the system returns the configured database URL when present; otherwise, it constructs the local SQLite URL for .runtime/catalog.db.
3. **Prepare CORS Origins**: When a consumer requests CORS origins, the system splits the configured comma-separated value, trims each entry, and removes blank values before returning the list.
4. **Supply Operational Defaults**: When environment values are absent, the system supplies configured defaults for service startup, media integration, demonstration access, and session behavior.

## 2. Application Configuration Loading

### Business Requirement

The system shall load runtime configuration for the catalog service from environment-backed settings, provide documented development defaults where configuration is absent, and derive normalized values needed by startup, database, and playback-related operations. This capability ensures that deployment-specific values can be supplied without source changes while dependent areas, including Community 0, Community 1, and Community 4, receive consistent configuration.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-7.1 | The system shall construct application settings from environment values and the .env file, while ignoring unrecognized configuration entries, as configured by SettingsConfigDict(env_file=".env", extra="ignore") in backend/app/core/config.py:23. | Critical |
| FR-7.2 | The system shall provide defaults for CORS origins, startup seeding, service port, manifest and DRM endpoints, and session lifetime when corresponding environment values are not supplied, as defined in backend/app/core/config.py:11-21. | High |
| FR-7.3 | The system shall use the configured database_url when present and shall otherwise return an asynchronous SQLite URL targeting .runtime/catalog.db beneath the application root, as implemented by resolved_database_url in backend/app/core/config.py:28-31. | Critical |
| FR-7.4 | The system shall split the configured comma-separated CORS origins value, trim whitespace from each origin, and exclude empty entries before exposing the origin list, as implemented by cors_origin_list in backend/app/core/config.py:34-36. | High |
| FR-7.5 | The system shall instantiate and expose a shared Settings object for consumers that require application configuration, including the dependent functionality in Community 0 and Community 4, as declared in backend/app/core/config.py:38. | High |
| FR-7.6 | The system shall make the session time-to-live configurable through session_ttl_seconds and shall default that value to 15 seconds when no environment value is supplied, as defined in backend/app/core/config.py:21. | High |

### Security Gaps & Considerations (Identified in Code)

- **Hard-Coded Demonstration Access Token** (FR-7.2): The configuration provides a fixed default demo_access_token of "lantern-demo-token". If this default is active in a deployed environment and accepted for access, the token is predictable and available to anyone with source access. (`backend/app/core/config.py:14`)
- **Hard-Coded Manifest Signing Secret** (FR-7.2): The configuration provides a fixed default manifest_signing_secret of "development-manifest-signing-secret". If the deployment does not override it, signatures created with this known secret may be reproducible by an unauthorized party. (`backend/app/core/config.py:19`)

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Session Timeout | The default session time-to-live shall be 15 seconds unless overridden through configuration. | backend/app/core/config.py:21 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-7.1 | A configured database URL takes precedence over the local SQLite fallback. |
| BR-7.2 | Blank CORS-origin segments are excluded after comma splitting and whitespace trimming. |
| BR-7.3 | Unrecognized entries in the environment configuration source are ignored. |

### Process Flow

1. **Create Settings**: At module initialization, the system creates a Settings instance that reads supported values from the environment and the .env file.
2. **Apply Defaults and Overrides**: The system uses supplied environment values where present and retains declared defaults for values that are absent.
3. **Resolve Derived Values**: When a consumer requests the database URL, the system returns the configured URL or derives a local asynchronous SQLite URL for .runtime/catalog.db.
4. **Prepare CORS Origins**: When a consumer requests CORS origins, the system splits the configured string, trims each value, and removes empty values before returning the list.

## 3. Database URL Resolution for Runtime Storage

### Business Requirement

The system shall resolve a database connection URL from runtime configuration so that deployments can supply their own storage endpoint while local execution remains operational without explicit database configuration. When no database URL is configured, the system shall provide a deterministic file-backed SQLite location for the catalog service.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-7.1 | The system shall return the configured database URL without modification when the database_url setting has a value. backend/app/core/config.py:27 | Critical |
| FR-7.2 | The system shall resolve a local file-backed SQLite database URL when no database_url setting is configured, ensuring that runtime storage is available by default. backend/app/core/config.py:27 | Critical |
| FR-7.3 | The system shall construct the fallback database file location beneath the application .runtime directory using the catalog.db filename. backend/app/core/config.py:27 | High |
| FR-7.4 | The system shall format the fallback connection string with the sqlite+aiosqlite scheme so that consumers can use the local SQLite database through the asynchronous SQLite driver. backend/app/core/config.py:27 | High |
| FR-7.5 | The system shall derive the fallback database location from the resolved configuration-file path rather than the process working directory, so runtime storage selection remains stable across launch locations. backend/app/core/config.py:27 | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-7.1 | A non-empty configured database_url takes precedence over the local SQLite fallback. |
| BR-7.2 | When database_url is absent or empty, the fallback database filename is catalog.db under the application .runtime directory. |

### Process Flow

1. **Read Runtime Database Configuration**: The system reads the database_url setting from the runtime configuration instance.
2. **Return Configured Connection URL**: When database_url has a value, the system returns that value as the resolved database URL.
3. **Derive Local Database Location**: When database_url is not configured, the system resolves the configuration file location and derives the .runtime/catalog.db location beneath the application directory.
4. **Format SQLite Connection URL**: The system formats the derived local path as a sqlite+aiosqlite URL and returns it for runtime storage initialization.

## 4. SQLite Storage Path Preparation

### Business Requirement

The system shall prepare the filesystem location required by a file-backed SQLite database before database resources are initialized, so that configured SQLite storage can be created without failing because its parent directory does not exist. It shall limit this preparation to applicable SQLite URLs and shall not create directories for in-memory database connections.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-7.1 | The system shall parse the supplied database connection URL through SQLAlchemy URL parsing before evaluating its driver or database location. backend/app/core/database.py:18 | Critical |
| FR-7.2 | The system shall prepare a storage path only when the parsed URL driver name begins with "sqlite", preventing filesystem preparation for non-SQLite database URLs. backend/app/core/database.py:19 | Critical |
| FR-7.3 | The system shall not create a directory when the parsed SQLite URL has no database location or when its database location is ":memory:", because neither condition represents a file-backed SQLite database. backend/app/core/database.py:19 | High |
| FR-7.4 | The system shall create the parent directory of an eligible SQLite database file path, including any missing ancestor directories, before the SQLite database is used. backend/app/core/database.py:20 | Critical |
| FR-7.5 | The system shall treat an already existing parent directory as acceptable and shall not fail solely because that directory is already present. backend/app/core/database.py:20 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-7.1 | Filesystem preparation applies only to file-backed SQLite database URLs. |
| BR-7.2 | The in-memory SQLite database identifier ":memory:" shall not result in directory creation. |

### Process Flow

1. **Receive Database URL**: The capability receives the configured database URL for inspection before database resources are initialized.
2. **Parse and Qualify SQLite Storage**: The capability parses the URL and determines whether it identifies a SQLite driver with a non-empty, non-memory database location.
3. **Prepare Parent Directory**: For a qualified file-backed SQLite location, the capability creates the database file's parent directory and any required ancestors while accepting directories that already exist.
4. **Continue Database Initialization**: After path preparation completes or is correctly skipped, database engine initialization can proceed using the configured database URL.

## 5. Core Configuration Resource Exposure

### Business Requirement

The system shall provide a stable public package interface for core configuration resources so that application components can obtain the Settings type and shared settings instance through a single core import location, reducing coupling to the configuration module’s internal location and supporting consistent configuration access across the application.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-7.1 | The system shall import and expose the Settings type from the core configuration module through the app.core package interface so consumers can reference the configuration type without importing app.core.config directly. backend/app/core/__init__.py:3 | High |
| FR-7.2 | The system shall import and expose the shared settings instance from the core configuration module through the app.core package interface so consumers use the configured application settings resource. backend/app/core/__init__.py:3 | Critical |
| FR-7.3 | The system shall define Settings and settings as the only public names exported by wildcard package imports, preventing unspecified package-level names from becoming part of the public interface. backend/app/core/__init__.py:5 | High |
| FR-7.4 | The system shall retain the app.core configuration exposure contract for consumers in Community 0, Community 1, and Community 4 that depend on core configuration resources. backend/app/core/__init__.py:3 | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-7.1 | Only Settings and settings are public exports of the app.core package interface. |

### Process Flow

1. **Load Core Package**: When the app.core package is imported, the package initialization module is evaluated.
2. **Resolve Configuration Resources**: The package initialization module imports Settings and settings from app.core.config. backend/app/core/__init__.py:3
3. **Publish Public Interface**: The package initialization module publishes Settings and settings through its explicit __all__ declaration. backend/app/core/__init__.py:5

## 6. CORS Origin List Normalization

### Business Requirement

The system shall convert the configured comma-separated CORS origin setting into a normalized list of usable origin values so that runtime CORS policy consumers can apply each configured origin consistently and exclude blank configuration entries.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-7.1 | The system shall derive the CORS origin list from the configured `cors_origins` setting when the `cors_origin_list` property is evaluated. backend/app/core/config.py:35 | High |
| FR-7.2 | The system shall split the configured CORS origins string on commas so that each comma-delimited origin is returned as an individual list candidate. backend/app/core/config.py:35 | High |
| FR-7.3 | The system shall remove leading and trailing whitespace from every comma-delimited CORS origin candidate before including it in the returned list. backend/app/core/config.py:35 | High |
| FR-7.4 | The system shall exclude empty origin candidates, including candidates made empty by whitespace trimming, from the returned CORS origin list. backend/app/core/config.py:35 | Critical |
| FR-7.5 | The system shall return the normalized configured origins as a list of strings for runtime consumers of application settings. backend/app/core/config.py:35 | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-7.1 | A configured origin is eligible for inclusion only when its trimmed value is non-empty. |
| BR-7.2 | Comma characters delimit configured origin values; surrounding whitespace does not form part of an origin value. |

### Process Flow

1. **Read CORS Origin Configuration**: The settings property reads the current comma-separated `cors_origins` configuration value when an origin list is requested.
2. **Separate Origin Candidates**: The property separates the configured string into individual candidates at each comma.
3. **Normalize Candidate Values**: The property trims surrounding whitespace from each candidate.
4. **Return Usable Origins**: The property filters blank normalized candidates and returns the remaining origin strings as a list.

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 0 | imports_from | backend_app_core_config | backend_tests_test_playback_additional | backend/app/core/config.py:1 |
| Community 0 | imports | backend_app_core_config_settings | backend_tests_test_playback_additional | backend/app/core/config.py:8 |
| Community 0 | uses | backend_app_core_config_settings | backend_app_services_playback_service_playbackservice | backend/app/core/config.py:8 |
| Community 0 | imports_from | backend_app_core_config | backend_app_routers_playback | backend/app/core/config.py:1 |
| Community 0 | imports_from | backend_app_core_config | backend_tests_test_playback_service | backend/app/core/config.py:1 |
| Community 0 | imports | backend_app_core_config_settings | backend_tests_test_playback_service | backend/app/core/config.py:8 |
| Community 0 | imports_from | backend_app_core_config | backend_app_services_playback_service | backend/app/core/config.py:1 |
| Community 0 | imports | backend_app_core_config_settings | backend_app_services_playback_service | backend/app/core/config.py:8 |
| Community 0 | uses | backend_app_core_config_settings | backend_app_services_playback_service_playbackdomainerror | backend/app/core/config.py:8 |
| Community 0 | imports_from | backend_app_core_config | backend_tests_test_playback_initialize_api | backend/app/core/config.py:1 |
| Community 4 | imports_from | backend_app_core_config | backend_app_core_database | backend/app/core/config.py:1 |
| Community 4 | contains | backend_app_core_database | backend_app_core_database_prepare_sqlite_path | backend/app/core/database.py:13 |
| Community 1 | imports_from | backend_app_core_config | backend_app_core_seed | backend/app/core/config.py:1 |
| Community 4 | imports_from | backend_app_core_config | backend_app_main | backend/app/core/config.py:1 |
| Community 0 | imports_from | backend_app_core_config | backend_tests_test_playback_heartbeat_api | backend/app/core/config.py:1 |
| Community 0 | calls | backend_app_core_config_settings | backend_tests_test_playback_additional_test_service_marks_movies_without_intro_and_rejects_invalid_resume_and_heartbeat | backend/app/core/config.py:8 |
| Community 0 | calls | backend_app_core_config_settings | backend_tests_test_playback_additional_test_service_rejects_foreign_profile_inactive_subscription_and_missing_content | backend/app/core/config.py:8 |
| Community 0 | calls | backend_app_core_config_settings | backend_tests_test_playback_service_test_initialize_rejects_maturity_above_profile_ceiling | backend/app/core/config.py:8 |
| Community 1 | references | backend_tests_conftest_session_factory | path |  |
| Community 0 | calls | backend_app_core_config_settings | backend_tests_test_playback_service_test_initialize_rejects_when_stream_allowance_is_full | backend/app/core/config.py:8 |

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-7.1 | Load Environment-Backed Settings | Critical | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| FR-7.2 | Provide Runtime Service Defaults | High | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| FR-7.3 | Resolve Database Connection URL | Critical | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| FR-7.4 | Provide Local SQLite Database Fallback | High | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| FR-7.5 | Normalize CORS Origin Values | High | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| FR-7.6 | Expose Shared Settings Instance | Medium | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| BR-7.1 | A configured database URL takes precedence over the local SQLite fallback. |  | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| BR-7.2 | Blank CORS origin segments shall not appear in the resolved CORS origin list. |  | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| BR-7.3 | When no database URL is configured, the local database file shall be located at .runtime/catalog.db relative to the application source hierarchy. |  | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| FR-7.1 | Load Environment-Backed Settings | Critical | [2. Application Configuration Loading](#2-application-configuration-loading) |
| FR-7.2 | Provide Runtime Configuration Defaults | High | [2. Application Configuration Loading](#2-application-configuration-loading) |
| FR-7.3 | Resolve the Database Connection URL | Critical | [2. Application Configuration Loading](#2-application-configuration-loading) |
| FR-7.4 | Normalize CORS Origins | High | [2. Application Configuration Loading](#2-application-configuration-loading) |
| FR-7.5 | Expose a Shared Settings Instance | High | [2. Application Configuration Loading](#2-application-configuration-loading) |
| FR-7.6 | Configure Session Expiration | High | [2. Application Configuration Loading](#2-application-configuration-loading) |
| BR-7.1 | A configured database URL takes precedence over the local SQLite fallback. |  | [2. Application Configuration Loading](#2-application-configuration-loading) |
| BR-7.2 | Blank CORS-origin segments are excluded after comma splitting and whitespace trimming. |  | [2. Application Configuration Loading](#2-application-configuration-loading) |
| BR-7.3 | Unrecognized entries in the environment configuration source are ignored. |  | [2. Application Configuration Loading](#2-application-configuration-loading) |
| FR-7.1 | Prefer Configured Database URL | Critical | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |
| FR-7.2 | Provide Local Storage Fallback | Critical | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |
| FR-7.3 | Locate Fallback Under Runtime Directory | High | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |
| FR-7.4 | Use Async SQLite Connection Format | High | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |
| FR-7.5 | Resolve an Absolute Fallback Location | Medium | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |
| BR-7.1 | A non-empty configured database_url takes precedence over the local SQLite fallback. |  | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |
| BR-7.2 | When database_url is absent or empty, the fallback database filename is catalog.db under the application .runtime directory. |  | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |
| FR-7.1 | Parse the configured database URL | Critical | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |
| FR-7.2 | Restrict preparation to SQLite drivers | Critical | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |
| FR-7.3 | Exclude absent and in-memory database locations | High | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |
| FR-7.4 | Create missing parent directories | Critical | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |
| FR-7.5 | Allow existing storage directories | High | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |
| BR-7.1 | Filesystem preparation applies only to file-backed SQLite database URLs. |  | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |
| BR-7.2 | The in-memory SQLite database identifier ":memory:" shall not result in directory creation. |  | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |
| FR-7.1 | Expose the Settings Type | High | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) |
| FR-7.2 | Expose Shared Settings Instance | Critical | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) |
| FR-7.3 | Define Explicit Public Exports | High | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) |
| FR-7.4 | Preserve Configuration Import Compatibility | Medium | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) |
| BR-7.1 | Only Settings and settings are public exports of the app.core package interface. |  | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) |
| FR-7.1 | Read Configured CORS Origins | High | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |
| FR-7.2 | Split Comma-Separated Origins | High | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |
| FR-7.3 | Trim Origin Whitespace | High | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |
| FR-7.4 | Exclude Blank Origin Entries | Critical | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |
| FR-7.5 | Return Origin Values as a List | Medium | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |
| BR-7.1 | A configured origin is eligible for inclusion only when its trimmed value is non-empty. |  | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |
| BR-7.2 | Comma characters delimit configured origin values; surrounding whitespace does not form part of an origin value. |  | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| backend_app_core_config_settings | backend/app/core/config.py | 8 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| backend_app_core_config | backend/app/core/config.py | 1 | [2. Application Configuration Loading](#2-application-configuration-loading) |
| backend_app_core_config_settings_resolved_database_url | backend/app/core/config.py | 27 | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |
| backend_app_core_database_prepare_sqlite_path | backend/app/core/database.py | 13 | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |
| backend_app_core_init | backend/app/core/__init__.py | 1 | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) |
| backend_app_core_config_settings_cors_origin_list | backend/app/core/config.py | 35 | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |
