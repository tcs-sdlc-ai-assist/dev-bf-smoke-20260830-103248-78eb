# Community 0

## Contents

- [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage)
- [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization)
- [3. Protected Playback Session API](#3-protected-playback-session-api)
- [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification)
- [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow)
- [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling)
- [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification)
- [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management)
- [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification)
- [10. Playback Resume Offset Management](#10-playback-resume-offset-management)
- [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility)
- [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement)
- [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback)
- [14. Public Catalog Discovery API](#14-public-catalog-discovery-api)
- [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup)
- [Related topics](#related-topics)
- [Slice relationships](#slice-relationships)
- [Area flow](#area-flow)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

This area owns protected playback session initialization, session liveness, entitlement enforcement, maturity checks, and concurrent-stream controls. It coordinates account profiles and subscriptions with catalog availability, resume offsets, and playback session persistence. It also defines and verifies the HTTP behavior for initialization and heartbeat requests.

### Slice relationships

```mermaid
flowchart TD
  backend_app_core_auth_demoidentity["backend_app_core_auth_demoidentity"] -->|references| backend_app_core_auth_get_demo_identity["backend_app_core_auth_get_demo_identity"]
  backend_app_core_auth_demoidentity["backend_app_core_auth_demoidentity"] -->|references| backend_app_routers_playback_heartbeat_session["backend_app_routers_playback_heartbeat_session"]
  backend_app_core_auth_demoidentity["backend_app_core_auth_demoidentity"] -->|references| backend_app_routers_playback_initialize_session["backend_app_routers_playback_initialize_session"]
  backend_app_core_auth_demoidentity["backend_app_core_auth_demoidentity"] -->|rationale_for| backend_app_core_auth_rationale_13["backend_app_core_auth_rationale_13"]
  backend_app_core_auth_demoidentity["backend_app_core_auth_demoidentity"] -->|imports| backend_app_routers_playback["routers/playback.py"]
  backend_app_core_auth_get_demo_identity["backend_app_core_auth_get_demo_identity"] -->|references| backend_app_routers_playback_heartbeat_session["backend_app_routers_playback_heartbeat_session"]
  backend_app_core_auth_get_demo_identity["backend_app_core_auth_get_demo_identity"] -->|references| backend_app_routers_playback_initialize_session["backend_app_routers_playback_initialize_session"]
  backend_app_core_auth_get_demo_identity["backend_app_core_auth_get_demo_identity"] -->|rationale_for| backend_app_core_auth_rationale_19["backend_app_core_auth_rationale_19"]
  backend_app_core_auth_get_demo_identity["backend_app_core_auth_get_demo_identity"] -->|imports| backend_app_routers_playback["routers/playback.py"]
  backend_app_core_database_get_session["backend_app_core_database_get_session"] -->|references| backend_app_core_database_py_asyncsession["backend_app_core_database_py_asyncsession"]
  backend_app_core_database_get_session["backend_app_core_database_get_session"] -->|references| backend_app_routers_catalog_get_catalog_service["backend_app_routers_catalog_get_catalog_service"]
  backend_app_core_database_get_session["backend_app_core_database_get_session"] -->|references| backend_app_routers_playback_get_playback_service["backend_app_routers_playback_get_playback_service"]
  backend_app_core_database_get_session["backend_app_core_database_get_session"] -->|rationale_for| backend_app_core_database_rationale_37["backend_app_core_database_rationale_37"]
  backend_app_core_database_get_session["backend_app_core_database_get_session"] -->|imports| backend_app_routers_catalog["routers/catalog.py"]
  backend_app_core_database_get_session["backend_app_core_database_get_session"] -->|imports| backend_app_routers_playback["routers/playback.py"]
  backend_app_models_account["backend_app_models_account"] -->|contains| backend_app_models_account_account["backend_app_models_account_account"]
  backend_app_models_account["backend_app_models_account"] -->|contains| backend_app_models_account_profile["Profile"]
  backend_app_models_account["backend_app_models_account"] -->|contains| backend_app_models_account_subscription["Subscription"]
  backend_app_models_account["backend_app_models_account"] -->|contains| backend_app_models_account_subscriptionstatus["backend_app_models_account_subscriptionstatus"]
  backend_app_models_account["backend_app_models_account"] -->|contains| backend_app_models_account_subscriptiontier["backend_app_models_account_subscriptiontier"]
  backend_app_models_account["backend_app_models_account"] -->|rationale_for| backend_app_models_account_rationale_1["backend_app_models_account_rationale_1"]
  backend_app_models_account["backend_app_models_account"] -->|imports_from| backend_app_services_playback_service["playback_service.py"]
  backend_app_models_account["backend_app_models_account"] -->|imports_from| backend_tests_test_playback_additional["test_playback_additional.py"]
  backend_app_models_account["backend_app_models_account"] -->|imports_from| backend_tests_test_playback_initialize_api["test_playback_initialize_api.py"]
```

### Area flow

```mermaid
flowchart TD
  backend_app_routers_catalog --> backend_app_repositories_catalog_repository_catalogrepository
  backend_app_routers_playback --> backend_app_services_playback_service_playbackservice
  backend_app_services_playback_service_playbackservice --> backend_app_services_session_store_sessionstore
  backend_app_services_playback_service_playbackservice --> backend_app_services_resume_store_resumestore
  backend_app_services_playback_service_playbackservice --> backend_app_models_account_profile
  backend_app_services_playback_service_playbackservice --> backend_app_models_account_subscription
```

## 1. Playback Validation Boundary Coverage

### Business Requirement

The system shall enforce playback entitlement, session integrity, request validation, and unavailable-content handling before playback proceeds, so that only authorized profiles with active subscriptions can create and maintain valid playback sessions and malformed client input is rejected predictably.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall reject playback initialization when the requested profile does not belong to the authenticated account and shall report the PROFILE_NOT_FOUND domain error before a playback session is created, as verified by backend/tests/test_playback_additional.py:71. | Critical |
| FR-0.2 | The system shall reject playback initialization for an account whose subscription is canceled and shall report the SUBSCRIPTION_INACTIVE domain error, as verified by backend/tests/test_playback_additional.py:74. | Critical |
| FR-0.3 | The system shall prevent playback initialization for missing or unpublished content and shall return a stable 404 response containing error CONTENT_UNAVAILABLE and message Title is not available for playback, as verified by backend/tests/test_playback_additional.py:77 and backend/tests/test_playback_additional.py:135. | Critical |
| FR-0.4 | The system shall mark movies without an intro as not skippable and shall provide null intro start metadata, as verified by backend/tests/test_playback_additional.py:91. | High |
| FR-0.5 | The system shall reject negative resume offsets rather than storing an invalid playback position, as verified by backend/tests/test_playback_additional.py:93. | High |
| FR-0.6 | The system shall reject a heartbeat for an unknown session with SESSION_NOT_FOUND and shall reject a heartbeat whose content does not match the initialized session with SESSION_MISMATCH, as verified by backend/tests/test_playback_additional.py:94 and backend/tests/test_playback_additional.py:98. | Critical |
| FR-0.7 | The system shall return HTTP 422 for initialization requests missing profile_id, containing an invalid profile UUID, or containing an empty or oversized device_id, as verified by backend/tests/test_playback_additional.py:110 through backend/tests/test_playback_additional.py:117. | High |
| FR-0.8 | The system shall return HTTP 422 when heartbeat buffered duration, bitrate, dropped-frame delta, or rebuffer-event delta is negative, and shall return HTTP 401 when the heartbeat request has no valid authorization token, as verified by backend/tests/test_playback_additional.py:121 through backend/tests/test_playback_additional.py:125. | Critical |
| FR-0.9 | The system shall reject malformed catalog path input with HTTP 404 and injection-like limit query input with HTTP 422 rather than producing a server error, as verified by backend/tests/test_playback_additional.py:141 through backend/tests/test_playback_additional.py:143. | High |

### Data Contract Examples

**Playback Heartbeat Request:**

```json
{
  "session_id": "<initialized session_id>",
  "profile_id": "<profile_id>",
  "content_id": "<content_id>",
  "current_position_sec": 0,
  "buffered_duration_sec": 0.0,
  "current_bitrate_kbps": 0,
  "dropped_frames_delta": 0,
  "rebuffer_events_delta": 0
}
```

**Unavailable Content Response:**

```json
{
  "error": "CONTENT_UNAVAILABLE",
  "message": "Title is not available for playback."
}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Input Size | The system shall reject an initialization request when device_id contains 256 characters. | backend/tests/test_playback_additional.py:116 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | A profile may initialize playback only under the account that owns that profile. |
| BR-0.2 | A canceled subscription is not eligible to initialize playback. |
| BR-0.3 | Only published and available titles may begin playback. |
| BR-0.4 | A heartbeat must remain bound to the same session, profile, and content established during initialization. |

### Process Flow

1. **Validate Initialization Request**: The system validates required initialization fields, UUID values, and device metadata before attempting playback initialization; malformed requests receive HTTP 422.
2. **Authorize Playback Entitlement**: The system verifies that the profile belongs to the authenticated account, that the subscription is active, and that the requested content is available before creating a session.
3. **Initialize Playback Metadata**: The system creates an authorized playback session and supplies title-specific metadata, including unavailable intro markers for movies without an intro.
4. **Accept Valid Heartbeats**: The system validates heartbeat telemetry and authorization, then verifies that the supplied session and content match the initialized playback session.
5. **Reject Invalid Continuation Requests**: The system rejects negative resume offsets, unknown sessions, mismatched heartbeat content, negative telemetry values, and unauthenticated requests without accepting invalid playback state.

## 2. Entitled Playback Session Initialization

### Business Requirement

The system shall initialize playback only for an authenticated account's eligible profile, active subscription, published title, and permitted maturity level, so that media access, concurrent-stream capacity, resume state, and playback delivery context remain protected by entitlement rules.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall confirm that the requested profile belongs to the authenticated account and shall reject an unavailable or foreign profile with the PROFILE_NOT_FOUND error and HTTP 403 response. Cite backend/app/services/playback_service.py:74-76. | Critical |
| FR-0.2 | The system shall require an ACTIVE subscription for the authenticated account and shall reject playback when no active subscription exists with SUBSCRIPTION_INACTIVE and HTTP 403. Cite backend/app/services/playback_service.py:77-81. | Critical |
| FR-0.3 | The system shall permit initialization only for a title matching the requested content identifier that is published, and shall return CONTENT_UNAVAILABLE with HTTP 404 when the title is absent or unpublished. Cite backend/app/services/playback_service.py:82-84. | High |
| FR-0.4 | The system shall deny playback with MATURITY_RESTRICTED and HTTP 403 when the title maturity rating exceeds the profile maturity-rating ceiling. Cite backend/app/services/playback_service.py:85-86 and backend/app/services/playback_service.py:176-177. | Critical |
| FR-0.5 | The system shall create an active playback session using the authenticated account, the subscription maximum concurrent-stream allowance, the validated profile, and the validated title before returning playback context. Cite backend/app/services/playback_service.py:87-92. | Critical |
| FR-0.6 | The system shall retrieve the profile-specific resume offset and return a session identifier, signed manifest URL, DRM license URL, resume offset, intro markers, credits marker, and heartbeat interval in the initialization response. Cite backend/app/services/playback_service.py:93-103. | High |
| FR-0.7 | The system shall refresh the reported session, reject expired or missing sessions with SESSION_NOT_FOUND, and reject a session whose account, profile, or content does not match the heartbeat request with SESSION_MISMATCH before persisting the resume position. Cite backend/app/services/playback_service.py:118-140. | Critical |

### Security Gaps & Considerations (Identified in Code)

- **Unvalidated DRM System Is Inserted into License URL Path** (FR-0.6): The DRM system value supplied by the client is lowercased and inserted directly into the license-server URL path without an allowlist or path-segment encoding. A value containing path delimiters may cause the returned license URL to reference an unintended location on the configured DRM host. (`backend/app/services/playback_service.py:164`)
- **Manifest Token Has No Explicit Expiration Claim** (FR-0.6): The manifest token signs only the content identifier and session identifier. The generated token contains no explicit expiration or issued-time value, so URL lifetime depends on validation outside this service rather than a time-bound signature. (`backend/app/services/playback_service.py:152-154`)

### Data Contract Examples

**Playback Initialization Request:**

```json
{
  "profile_id": "<UUID>",
  "content_id": "<UUID>",
  "device_info": {
    "drm_system": "<string>"
  }
}
```

**Playback Initialization Response:**

```json
{
  "session_id": "<UUID>",
  "playback_manifest_url": "<signed manifest URL>",
  "drm_license_server_url": "<DRM license URL>",
  "resume_offset_sec": "<stored offset>",
  "intro_markers": {
    "skip_available": "<boolean>",
    "start_sec": "<number or null>",
    "end_sec": "<number or null>"
  },
  "credits_marker": {
    "start_sec": 3120
  },
  "heartbeat_interval_sec": 5
}
```

**Playback Heartbeat Request:**

```json
{
  "session_id": "<UUID>",
  "profile_id": "<UUID>",
  "content_id": "<UUID>",
  "current_position_sec": "<number>"
}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Capacity | The system shall apply the active subscription's maximum concurrent-stream value when creating a playback session. | backend/app/services/playback_service.py:87-92 |
| Timing | The initialization response shall instruct the client to send playback heartbeats at a 5-second interval. | backend/app/services/playback_service.py:95-103 |
| Fail-Closed Authorization | The maturity comparison shall treat an unrecognized title rating as rank 5 and an unrecognized profile ceiling as rank -1, causing access to be denied unless the profile ceiling is recognized and sufficient. | backend/app/services/playback_service.py:176-177 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | Only series titles provide intro-skip availability and fixed intro markers from 120 to 195 seconds; other content types return no intro marker boundaries. |
| BR-0.2 | Playback initialization returns a credits marker beginning at 3120 seconds. |
| BR-0.3 | A heartbeat may update resume state only when the active session belongs to the authenticated account and matches the requested profile and content. |

### Process Flow

1. **Validate Playback Eligibility**: The service retrieves the requested profile for the authenticated account, verifies an active subscription, retrieves a published title, and evaluates the title against the profile maturity ceiling.
2. **Reserve Playback Capacity**: After entitlement checks pass, the service creates an active session using the subscription's concurrent-stream allowance and the validated account, profile, and title identifiers.
3. **Build Initialization Context**: The service retrieves the saved resume offset, derives intro metadata from the content type, signs a manifest URL, selects a DRM license URL, and returns the playback context.
4. **Process Playback Heartbeats**: The service refreshes the active session, verifies that its account, profile, and content match the heartbeat request, persists the reported position, and returns an acknowledgement.

## 3. Protected Playback Session API

### Business Requirement

The system shall provide protected API operations that initialize playback sessions and record playback heartbeats for an authenticated account, so that eligible viewers receive playback context while active-stream limits, session state, and resume progress are enforced through the playback service.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall expose a POST endpoint at /api/v1/playback/session/initialize that accepts a PlaybackInitializeRequest and returns a PlaybackInitializeResponse when session initialization succeeds. Cite backend/app/routers/playback.py:35-38. | Critical |
| FR-0.2 | The system shall obtain the authenticated DemoIdentity through get_demo_identity and shall initialize playback using identity.account_id rather than a caller-supplied account identifier. Cite backend/app/routers/playback.py:37-38 and backend/app/routers/playback.py:53. | Critical |
| FR-0.3 | The system shall return HTTP 403 with error CONCURRENT_STREAMS_EXCEEDED when session initialization raises ConcurrentStreamsExceededError, informing the account that the maximum of two active streams has been reached. Cite backend/app/routers/playback.py:54-55. | Critical |
| FR-0.4 | The system shall translate a PlaybackDomainError raised during initialization into a JSON response using the error's status_code, error identifier, and message. Cite backend/app/routers/playback.py:56-57. | High |
| FR-0.5 | The system shall expose a POST endpoint at /api/v1/playback/session/heartbeat that accepts a PlaybackHeartbeatRequest, obtains the authenticated account identity, and delegates heartbeat processing to the playback service. Cite backend/app/routers/playback.py:60-68 and backend/app/routers/playback.py:80. | Critical |
| FR-0.6 | The system shall translate a PlaybackDomainError raised during heartbeat processing into a JSON response using the error's status_code, error identifier, and message. Cite backend/app/routers/playback.py:81-85. | High |
| FR-0.7 | The system shall construct the PlaybackService with the request database session and shared session and resume stores before processing playback operations. Cite backend/app/routers/playback.py:24-32. | High |

### Data Contract Examples

**Concurrent Streams Exceeded Error Response:**

```json
{"error":"CONCURRENT_STREAMS_EXCEEDED","message":"Account has reached maximum active streams (2). Stop playback on another device to continue."}
```

**Playback Domain Error Response:**

```json
{"error":"<PlaybackDomainError.error>","message":"<PlaybackDomainError.message>"}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Concurrency | The system shall reject playback session initialization when an account has reached the maximum of two active streams. | backend/app/routers/playback.py:55 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | An account may have no more than two active playback streams; a further initialization request is denied with HTTP 403. |
| BR-0.2 | Playback initialization and heartbeat processing operate against the authenticated account identity. |

### Process Flow

1. **Resolve Request Dependencies**: The API resolves the authenticated DemoIdentity, request database session, and PlaybackService dependency for the requested playback operation.
2. **Initialize Playback Session**: For a session initialization request, the API passes the authenticated account identifier and PlaybackInitializeRequest to the playback service.
3. **Handle Initialization Outcome**: The API returns the playback initialization response on success, returns a 403 concurrent-stream response when the active-stream limit is exceeded, or returns the structured playback domain error.
4. **Record Playback Heartbeat**: For a heartbeat request, the API passes the authenticated account identifier and PlaybackHeartbeatRequest to the playback service so that session state and reported playback position can be refreshed.
5. **Handle Heartbeat Outcome**: The API returns the heartbeat acknowledgement on success or returns a structured playback domain error when heartbeat processing is rejected.

## 4. Playback Domain Rule Verification

### Business Requirement

The system shall initialize playback only for entitled profiles that satisfy maturity and concurrent-stream allowances, returning usable playback context while persisting active session state. These rules protect restricted content, enforce subscription limits, and ensure that an approved playback start provides the client with manifest, DRM, resume, and introductory-content information.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall initialize playback for an account with an active subscription and an entitled profile, persist one active session for the account, and return playback context; the verified initialization produces one active session in backend/tests/test_playback_service.py:53-58. | Critical |
| FR-0.2 | The system shall reject playback when a title's maturity rating exceeds the requesting profile's maturity-rating ceiling, returning a PlaybackDomainError with error value MATURITY_RESTRICTED and a Profile PIN required message, as verified in backend/tests/test_playback_service.py:62-68. | Critical |
| FR-0.3 | The system shall reject a playback initialization that exceeds the account subscription's maximum concurrent-stream allowance; after two successful starts under the configured STANDARD entitlement, the third start raises ConcurrentStreamsExceededError in backend/tests/test_playback_service.py:72-79. | Critical |
| FR-0.4 | The system shall return a playback manifest URL based on the configured manifest base URL and a Widevine DRM license-server URL based on the configured DRM license-server base URL, as verified in backend/tests/test_playback_service.py:53 and backend/tests/test_playback_service.py:56-57. | High |
| FR-0.5 | The system shall return a zero-second resume offset for a newly initialized playback session and shall indicate when introductory-content skipping is available, as verified in backend/tests/test_playback_service.py:54-55. | High |

### Data Contract Examples

**Playback Initialization Request:**

```json
{
  "profile_id": "<UUID>",
  "content_id": "<UUID>",
  "device_info": {
    "device_id": "test-device",
    "device_type": "WEB",
    "drm_system": "WIDEVINE",
    "max_supported_resolution": "1080p",
    "supports_hdr10": false
  }
}
```

**Successful Playback Context:**

```json
{
  "resume_offset_sec": 0,
  "intro_markers": {
    "skip_available": true
  },
  "playback_manifest_url": "https://media.test/<path>",
  "drm_license_server_url": "https://drm.test/v1/widevine/license"
}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Concurrency | For the configured STANDARD subscription entitlement used by this workflow, the system shall allow at most two concurrent streams and shall reject a third initialization attempt. | backend/tests/test_playback_service.py:29, backend/tests/test_playback_service.py:76-79 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | A profile with a PG maturity-rating ceiling shall not start playback of a TV-MA title. |
| BR-0.2 | A STANDARD entitlement configured with a maximum of two concurrent streams shall reject the third simultaneous playback start. |
| BR-0.3 | A newly initialized playback session shall begin with a resume offset of zero seconds. |

### Process Flow

1. **Prepare playback request**: The caller supplies the requesting profile identifier, selected content identifier, and device information including DRM system and supported resolution.
2. **Validate entitlement and content access**: The system evaluates the account subscription and profile eligibility, then rejects a title whose maturity rating exceeds the profile ceiling.
3. **Apply stream allowance**: The system checks the account's active-stream allowance before creating a session and rejects initialization when the allowance is full.
4. **Create active session and return context**: For an approved request, the system records an active session and returns resume, introductory-content, playback-manifest, and DRM license-server information.

## 5. Playback Entitlement and Signing Workflow

### Business Requirement

The system shall initialize playback only for an authenticated account that owns the selected profile, has an active subscription, requests published content, and satisfies the profile maturity ceiling; it shall then reserve stream capacity, recover the profile-specific resume position, and issue signed playback context so that playback access is authorized, constrained by subscription entitlement, and tailored to the selected content.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| AREA-001 | The system shall load the requested profile only when its profile identifier and account identifier match the authenticated account, and shall reject an unavailable profile with the PROFILE_NOT_FOUND error and HTTP 403 status. Cite backend/app/services/playback_service.py:74-76. | Critical |
| AREA-002 | The system shall require an ACTIVE subscription for the authenticated account before playback is initialized and shall return SUBSCRIPTION_INACTIVE with HTTP 403 when no active subscription exists. Cite backend/app/services/playback_service.py:77-81. | Critical |
| AREA-003 | The system shall initialize playback only for a title whose content identifier matches the request and whose is_published value is true, and shall return CONTENT_UNAVAILABLE with HTTP 404 when the title cannot be selected. Cite backend/app/services/playback_service.py:82-84. | Critical |
| AREA-004 | The system shall deny playback when the selected title's maturity rating exceeds the profile maturity-rating ceiling, returning MATURITY_RESTRICTED with HTTP 403; unrecognized title ratings shall be treated as the highest rank and unrecognized ceilings shall deny access. Cite backend/app/services/playback_service.py:85-86 and backend/app/services/playback_service.py:175-177. | Critical |
| AREA-005 | The system shall create an active playback session using the authenticated account, the subscription's max_concurrent_streams limit, the owned profile, and the selected title before returning playback context. Cite backend/app/services/playback_service.py:87-92. | High |
| AREA-006 | The system shall return the created session identifier, a signed manifest URL, a DRM license-server URL for the requested DRM system, the stored resume offset, content-type-dependent intro markers, a credits marker, and a five-second heartbeat interval. Cite backend/app/services/playback_service.py:93-103. | High |
| AREA-007 | The system shall refresh the requested playback session and reject it when the session is missing or expired, or when its account, profile, or content does not match the heartbeat request; a valid heartbeat shall persist the reported current position as the resume offset. Cite backend/app/services/playback_service.py:120-143. | Critical |
| AREA-008 | The system shall generate the manifest token as an HMAC-SHA256 digest over the content identifier and session identifier using the configured manifest signing secret, and shall append that token to the configured manifest URL. Cite backend/app/services/playback_service.py:145-160. | High |

### Security Gaps & Considerations (Identified in Code)

- **Unvalidated DRM System Is Embedded in License URL** (AREA-006): The system lowercases the client-supplied drm_system value and interpolates it directly into the DRM license URL path without allow-list validation or path-component encoding. A value containing URL-reserved path content can alter the returned path beneath the configured license-server base URL. (`backend/app/services/playback_service.py:162-173`)

### Data Contract Examples

**Playback Initialization Request:**

```json
{
  "profile_id": "<UUID>",
  "content_id": "<UUID>",
  "device_info": {
    "drm_system": "<string>"
  }
}
```

**Playback Initialization Response:**

```json
{
  "session_id": "<UUID>",
  "playback_manifest_url": "<signed manifest URL>",
  "drm_license_server_url": "<DRM license URL>",
  "resume_offset_sec": "<stored offset>",
  "intro_markers": {
    "skip_available": "<boolean>",
    "start_sec": "<number or null>",
    "end_sec": "<number or null>"
  },
  "credits_marker": {
    "start_sec": 3120
  },
  "heartbeat_interval_sec": 5
}
```

**Playback Heartbeat Request:**

```json
{
  "session_id": "<UUID>",
  "profile_id": "<UUID>",
  "content_id": "<UUID>",
  "current_position_sec": "<number>"
}
```

**Playback Heartbeat Response:**

```json
{}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Capacity | The system shall apply the active subscription's max_concurrent_streams value when creating a playback session and shall not proceed when the session store reports that stream capacity is exhausted. | backend/app/services/playback_service.py:70-72, backend/app/services/playback_service.py:87-92 |
| Operational Timing | The system shall advertise a heartbeat interval of 5 seconds in every successful playback initialization response. | backend/app/services/playback_service.py:102 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | A profile may start playback only when it belongs to the authenticated account. |
| BR-0.2 | Playback requires an active subscription and published content. |
| BR-0.3 | Series receive intro skipping availability with markers from 120 through 195 seconds; other content does not receive intro marker times. |
| BR-0.4 | All successful playback initialization responses identify credits as starting at 3120 seconds. |

### Process Flow

1. **Authorize the Playback Request**: The system receives an authenticated account identifier and initialization request, verifies profile ownership, and verifies that the account has an active subscription.
2. **Validate Content Eligibility**: The system selects the requested published title and compares its maturity rating with the selected profile's maturity ceiling before permitting playback.
3. **Reserve Playback Capacity**: The system creates a session using the subscription concurrency limit, the profile, and the title, preventing initialization when no stream capacity remains.
4. **Issue Playback Metadata**: The system retrieves the resume offset, derives intro markers from the content type, creates signed manifest access context, selects the DRM license URL, and returns the playback response.
5. **Process Playback Heartbeats**: The system refreshes the active session, verifies that the authenticated account, profile, and content match the session, persists the current position, and acknowledges the heartbeat.

## 6. Playback Domain Failure Handling

### Business Requirement

The system shall provide structured, HTTP-safe playback failure information while preventing unauthorized, unavailable, maturity-restricted, expired, or mismatched playback activity. This ensures clients receive stable machine-readable failure codes and user-visible explanations while playback initialization and heartbeat processing fail before protected playback state or resume data can be issued or changed.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall represent playback domain failures with a stable machine-readable error code, a user-visible message, and an HTTP status code, and shall retain each value on the raised failure object for an API layer to consume. Cite: backend/app/services/playback_service.py:30-41. | Critical |
| FR-0.2 | The system shall reject playback initialization with PROFILE_NOT_FOUND and HTTP 403 when the requested profile is not found for the authenticated account. Cite: backend/app/services/playback_service.py:74-76. | Critical |
| FR-0.3 | The system shall reject playback initialization with SUBSCRIPTION_INACTIVE and HTTP 403 when the account lacks an active subscription, and shall reject it with CONTENT_UNAVAILABLE and HTTP 404 when the requested title is absent or unpublished. Cite: backend/app/services/playback_service.py:77-84. | Critical |
| FR-0.4 | The system shall reject initialization with MATURITY_RESTRICTED and HTTP 403 when the profile maturity-rating ceiling does not permit the selected title's maturity rating. Cite: backend/app/services/playback_service.py:85-86 and backend/app/services/playback_service.py:182-183. | Critical |
| FR-0.5 | The system shall reject a heartbeat with SESSION_NOT_FOUND and HTTP 404 when its playback session cannot be refreshed, and shall reject it with SESSION_MISMATCH and HTTP 403 when the active session does not belong to the authenticated account or does not match the submitted profile and content. Cite: backend/app/services/playback_service.py:121-137. | Critical |
| FR-0.6 | The system shall persist the reported resume position only after the heartbeat session has been found and verified against the authenticated account, profile, and content, and shall then return a heartbeat acknowledgement. Cite: backend/app/services/playback_service.py:128-144. | High |
| FR-0.7 | The system shall issue a playback manifest URL containing an HMAC-SHA256 token derived from the content identifier and newly created session identifier using the configured manifest signing secret. Cite: backend/app/services/playback_service.py:156-158. | High |

### Security Gaps & Considerations (Identified in Code)

- **Unvalidated DRM System in License URL Path** (FR-0.7): The system interpolates the client-supplied DRM system, after lowercasing only, into the DRM license URL path. Because the excerpt does not show an allowlist or path-segment validation, values containing URL delimiters or path characters can alter the generated endpoint path or query portion. (`backend/app/services/playback_service.py:160-169`)

### Data Contract Examples

**Playback Initialization Success Response:**

```json
{
  "session_id": "<session_id>",
  "playback_manifest_url": "<signed_manifest_url>",
  "drm_license_server_url": "<drm_license_server_url>",
  "resume_offset_sec": "<resume_offset_sec>",
  "intro_markers": {
    "skip_available": true,
    "start_sec": 120,
    "end_sec": 195
  },
  "credits_marker": {
    "start_sec": 3120
  },
  "heartbeat_interval_sec": 5
}
```

**Playback Heartbeat Success Response:**

```json
{}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Concurrency | The system shall create playback sessions subject to the active subscription's configured maximum concurrent-stream limit. | backend/app/services/playback_service.py:87-92 |
| Timing | The system shall return a playback heartbeat interval of 5 seconds in a successful playback initialization response. | backend/app/services/playback_service.py:95-103 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | A profile is eligible for playback only when it belongs to the authenticated account. |
| BR-0.2 | Playback requires an active subscription and a published title. |
| BR-0.3 | Unknown title ratings are treated as the most restrictive rank, while an unknown profile ceiling permits no rating. |
| BR-0.4 | Resume position updates are permitted only for an active session that matches the authenticated account, requested profile, and requested content. |

### Process Flow

1. **Construct a Domain Failure**: When a playback validation condition fails, the system constructs a PlaybackDomainError containing the stable error code, user-visible message, and HTTP status code.
2. **Validate Playback Initialization Eligibility**: The system verifies profile ownership, active subscription status, published-title availability, and maturity eligibility before it creates a playback session or returns playback context.
3. **Issue the Authorized Playback Context**: After successful validation, the system creates a session within the subscription stream limit, obtains the stored resume offset, signs the manifest URL, and returns marker metadata and heartbeat timing.
4. **Validate Heartbeat Session Binding**: The system refreshes the submitted session and verifies that its account, profile, and content match the heartbeat before it persists the current resume position.

## 7. Playback Initialization HTTP Contract Verification

### Business Requirement

The system shall provide a protected playback-session initialization endpoint that admits entitled viewers to published content, returns the complete playback bootstrap information required by clients, and rejects unauthorized, maturity-restricted, and over-capacity requests with stable HTTP status codes and error bodies. This contract protects content access controls and enables clients to handle playback admission outcomes predictably.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall reject a playback initialization request that does not provide a valid bearer token with HTTP 401. backend/tests/test_playback_initialize_api.py:63-65 | Critical |
| FR-0.2 | The system shall accept an initialization payload containing profile_id, content_id, and device_info with device_id, device_type, drm_system, max_supported_resolution, and supports_hdr10 for a published series title. backend/tests/test_playback_initialize_api.py:45-47 | High |
| FR-0.3 | The system shall return HTTP 200 with exactly session_id, playback_manifest_url, drm_license_server_url, resume_offset_sec, intro_markers, credits_marker, and heartbeat_interval_sec when playback initialization succeeds. backend/tests/test_playback_initialize_api.py:54-59 | Critical |
| FR-0.4 | The system shall return heartbeat_interval_sec as 5 and shall return intro_markers with skip_available set to true, start_sec set to 120, and end_sec set to 195 for the verified successful initialization scenario. backend/tests/test_playback_initialize_api.py:58-59 | High |
| FR-0.5 | The system shall reject playback initialization for content above the profile maturity ceiling with HTTP 403 and the exact body {"error":"MATURITY_RESTRICTED","message":"Profile PIN required for TV-MA content."}. backend/tests/test_playback_initialize_api.py:70-77 | Critical |
| FR-0.6 | The system shall reject a third active playback initialization after two successful initializations for an account with a two-stream limit, returning HTTP 403 and the exact CONCURRENT_STREAMS_EXCEEDED error body. backend/tests/test_playback_initialize_api.py:82-89 | Critical |

### Data Contract Examples

**Playback Initialization Request:**

```python
{"profile_id": settings.demo_adult_profile_id, "content_id": str(title.title_id), "device_info": {"device_id": "web-1", "device_type": "WEB", "drm_system": "WIDEVINE", "max_supported_resolution": "1080p", "supports_hdr10": False}}
```

**Maturity Restriction Response:**

```json
{"error":"MATURITY_RESTRICTED","message":"Profile PIN required for TV-MA content."}
```

**Concurrent Streams Exceeded Response:**

```json
{"error":"CONCURRENT_STREAMS_EXCEEDED","message":"Account has reached maximum active streams (2). Stop playback on another device to continue."}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Capacity | The system shall enforce a maximum of two concurrent active streams for the seeded STANDARD subscription scenario, rejecting the third initialization attempt. | backend/tests/test_playback_initialize_api.py:31, backend/tests/test_playback_initialize_api.py:85-89 |
| Timing | The system shall provide a heartbeat interval of 5 seconds in the successful playback initialization response. | backend/tests/test_playback_initialize_api.py:58 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | A profile whose maturity ceiling is PG shall not initialize playback for TV-MA content. |
| BR-0.2 | An account with a maximum of two concurrent streams shall not initialize a third active playback session. |

### Process Flow

1. **Authenticate Initialization Request**: The system receives a POST request for /api/v1/playback/session/initialize and validates the bearer token before admitting the request.
2. **Validate Viewer and Content Eligibility**: The system evaluates the requested profile and published content, including whether the content maturity rating is permitted by the profile maturity ceiling.
3. **Enforce Active Stream Capacity**: The system checks active playback admission against the account stream limit and denies initialization when the permitted number of active streams has been reached.
4. **Return Playback Bootstrap Data**: For an admitted request, the system returns the session identifier, playback and DRM URLs, resume offset, intro and credits markers, and heartbeat interval required to begin playback.

## 8. Concurrent Playback Session Management

### Business Requirement

The system shall maintain short-lived active playback sessions for each account so that playback admission respects the account's simultaneous-stream allowance, authorized account/profile/content bindings remain available during session refresh, and abandoned sessions cease consuming capacity after their configured lifetime.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall serialize session admission and expiry cleanup while holding an asynchronous lock so that concurrent requests cannot independently admit sessions against stale account capacity. Cite backend/app/services/session_store.py:58. | Critical |
| FR-0.2 | The system shall count live sessions belonging to the requesting account and shall reject a new session by raising ConcurrentStreamsExceededError when that count is greater than or equal to max_concurrent_streams. Cite backend/app/services/session_store.py:60-62. | Critical |
| FR-0.3 | The system shall issue a new UUID for each admitted session and persist the account identifier together with the optional authorized profile and content identifiers. Cite backend/app/services/session_store.py:63-66. | High |
| FR-0.4 | The system shall remove expired entries before refresh, return no session when the requested identifier is absent or expired, and renew the expiry only for an existing live session. Cite backend/app/services/session_store.py:81-94. | Critical |
| FR-0.5 | The system shall purge expired entries before calculating an account's active-session total and shall return only sessions whose stored account identifier matches the requested account. Cite backend/app/services/session_store.py:96-108. | High |
| FR-0.6 | The system shall clear all stored active sessions while holding the asynchronous lock when a test or process-reset operation invokes clear. Cite backend/app/services/session_store.py:110-113. | Medium |

### Security Gaps & Considerations (Identified in Code)

- **Stream allowance is limited to one process** (FR-0.1, FR-0.2): The store maintains sessions only in in-memory process state and describes admission as atomic per process. In a deployment with multiple application processes, the same account can be admitted independently by each process, allowing its effective simultaneous-stream usage to exceed max_concurrent_streams. (`backend/app/services/session_store.py:25`)

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Timeout | Newly admitted sessions shall use a configurable lifetime of ttl_seconds, with a default of 15 seconds. | backend/app/services/session_store.py:27-35 |
| Concurrency | Session creation, refresh, active-session counting, and clearing shall execute under one asynchronous lock within the process. | backend/app/services/session_store.py:58, backend/app/services/session_store.py:81, backend/app/services/session_store.py:104, backend/app/services/session_store.py:112 |
| Expiry | A session shall be treated as expired when expires_at is less than or equal to the current monotonic clock value. | backend/app/services/session_store.py:117-120 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | An account may not receive an additional playback session when its live-session total meets its supplied simultaneous-stream allowance. |
| BR-0.2 | Expired sessions do not consume stream capacity and cannot be refreshed. |
| BR-0.3 | A successful refresh preserves the session's account, profile, and content authorization bindings while extending its expiry. |

### Process Flow

1. **Request session admission**: A caller supplies an account identifier, a simultaneous-stream allowance, and optionally the authorized profile and content identifiers.
2. **Remove stale sessions and evaluate capacity**: The store acquires its asynchronous lock, removes sessions whose expiry has elapsed, and counts the remaining sessions for the requesting account.
3. **Create or reject the session**: When capacity remains, the store generates a UUID and stores an ActiveSession with an expiry based on the configured lifetime; otherwise, it raises ConcurrentStreamsExceededError.
4. **Refresh playback activity**: When playback activity is received, the store removes expired sessions, finds the requested live session, and replaces it with an equivalent session whose expiry is renewed.
5. **Release capacity after inactivity**: On subsequent create, refresh, or count operations, expired sessions are removed so they no longer contribute to the account's active-session total.

## 9. Demo Entitlement Setup for Playback Verification

### Business Requirement

The system shall establish a committed demo account entitlement with an active Standard subscription and an Adult profile whose maturity ceiling can be selected by the test, so that protected playback initialization can be verified against authenticated access, maturity restrictions, and concurrent-stream limits using the configured demo identity.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall create the demo account using the configured demo account identifier and associate it with the demo email address before playback initialization is exercised. backend/tests/test_playback_initialize_api.py:32 | Critical |
| FR-0.2 | The system shall attach an active Standard subscription to the demo account with a current period beginning at setup time, ending one day later, a maximum of two concurrent streams, and a maximum resolution of 1080p. backend/tests/test_playback_initialize_api.py:33 | Critical |
| FR-0.3 | The system shall attach an Adult profile using the configured demo adult profile identifier and shall apply the maturity ceiling supplied to the setup operation. backend/tests/test_playback_initialize_api.py:34 | High |
| FR-0.4 | The system shall add the configured demo account and its associated entitlement records to the temporary session and shall commit them before a playback initialization request is evaluated. backend/tests/test_playback_initialize_api.py:35-36 | Critical |
| FR-0.5 | The system shall permit the demo profile maturity ceiling to be set to a more restrictive value so that playback initialization can reject content above that ceiling with the documented maturity response. backend/tests/test_playback_initialize_api.py:25, backend/tests/test_playback_initialize_api.py:81-85 | High |

### Data Contract Examples

**Playback Initialization Request:**

```json
{"profile_id":"settings.demo_adult_profile_id","content_id":"<published-title-id>","device_info":{"device_id":"web-1","device_type":"WEB","drm_system":"WIDEVINE","max_supported_resolution":"1080p","supports_hdr10":false}}
```

**Maturity Restriction Response:**

```json
{"error":"MATURITY_RESTRICTED","message":"Profile PIN required for TV-MA content."}
```

**Concurrent Streams Restriction Response:**

```json
{"error":"CONCURRENT_STREAMS_EXCEEDED","message":"Account has reached maximum active streams (2). Stop playback on another device to continue."}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Concurrency | The demo entitlement shall limit the account to two concurrent playback streams; a third active initialization is rejected. | backend/tests/test_playback_initialize_api.py:33, backend/tests/test_playback_initialize_api.py:90-96 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | A demo entitlement is valid only while its subscription status is ACTIVE and its current period has not expired. |
| BR-0.2 | Content above the configured profile maturity ceiling requires a maturity restriction response rather than successful playback initialization. |
| BR-0.3 | The account may maintain no more than two active playback streams at one time. |

### Process Flow

1. **Create demo identity**: The setup operation constructs an account using the configured demo account identifier and assigns the demo email address.
2. **Attach playback entitlement**: The setup operation attaches an active Standard subscription with a one-day current period, 1080p maximum resolution, and a two-stream limit.
3. **Attach profile access policy**: The setup operation attaches the configured Adult profile and applies the requested maturity ceiling for the verification scenario.
4. **Commit verification state**: The setup operation adds the account to the temporary database session and commits the account, subscription, and profile before playback verification proceeds.

## 10. Playback Resume Offset Management

### Business Requirement

The system shall maintain playback resume offsets in memory for each account, profile, and content combination so that playback can resume from the last recorded position while keeping positions isolated by their owning identifiers. The system shall return a zero-second position when no offset exists, reject invalid negative positions, and support clearing all stored positions for test or process-reset use.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall store each resume offset using the combined account identifier, profile identifier, and content identifier as its lookup key, preventing one stored position from replacing a position associated with a different identifier combination. backend/app/services/resume_store.py:12 | Critical |
| FR-0.2 | The system shall return a saved resume offset when one exists and shall return zero seconds when no offset is stored for the requested account, profile, and content combination. backend/app/services/resume_store.py:28 | High |
| FR-0.3 | The system shall persist the latest non-negative playback position in seconds for the specified account, profile, and content combination. backend/app/services/resume_store.py:46 | Critical |
| FR-0.4 | The system shall reject a requested resume offset that is less than zero by raising a ValueError and shall not persist that invalid position. backend/app/services/resume_store.py:43-44 | High |
| FR-0.5 | The system shall remove all saved resume positions when a clear operation is invoked for test or process-reset use. backend/app/services/resume_store.py:50-51 | Medium |

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Concurrency | The system shall serialize concurrent reads, writes, and clearing of in-memory resume offsets through a shared asynchronous lock. | backend/app/services/resume_store.py:13, backend/app/services/resume_store.py:27-28, backend/app/services/resume_store.py:45-46, backend/app/services/resume_store.py:50-51 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | A resume offset must be zero or greater. |
| BR-0.2 | When no stored position exists for the requested account, profile, and content combination, playback begins at zero seconds. |

### Process Flow

1. **Request Resume Position**: A caller supplies the account, profile, and content identifiers for the playback item whose stored position is needed.
2. **Read Stored Offset**: The system acquires the asynchronous lock and looks up the combined identifier key, returning the stored value or zero when the key is absent.
3. **Record Playback Progress**: A caller supplies the latest observed playback position, and the system rejects negative values before acquiring the lock and saving the valid value.
4. **Reset Resume State**: For test or process-reset use, the system acquires the lock and removes every saved resume position.

## 11. Profile-Based Playback Eligibility

### Business Requirement

The system shall persist account-scoped playback profiles with maturity, child-profile, language, avatar, and optional PIN-hash settings so that playback eligibility decisions can use the selected profile's configured restrictions and preferences while keeping each profile associated with its owning account.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall persist every profile with a non-null account identifier that references an account and deletes the profile when its owning account is deleted, as defined by the foreign key with `ondelete="CASCADE"` in backend/app/models/account.py:68. | Critical |
| FR-0.2 | The system shall assign each persisted profile a UUID primary key by default, as defined by the `profile_id` mapped primary-key column in backend/app/models/account.py:67. | High |
| FR-0.3 | The system shall require a profile name of no more than 64 characters and a non-null avatar URL for every profile, as defined by `profile_name` and `avatar_url` in backend/app/models/account.py:69-70. | High |
| FR-0.4 | The system shall store whether a profile is a child profile and shall default the classification to false when no value is supplied, as defined by `is_kids_profile` in backend/app/models/account.py:71. | High |
| FR-0.5 | The system shall store a non-null maturity-rating ceiling for each profile and shall default that ceiling to `TV-MA` when no value is supplied, as defined by `maturity_rating_ceiling` in backend/app/models/account.py:72. | Critical |
| FR-0.6 | The system shall support an optional stored PIN hash for a profile and shall allow the value to be absent when PIN protection is not configured, as defined by nullable `pin_hash` in backend/app/models/account.py:73. | High |
| FR-0.7 | The system shall store a non-null language preference of no more than 10 characters for each profile and shall default it to `en` when no value is supplied, as defined by `language_preference` in backend/app/models/account.py:74. | Medium |
| FR-0.8 | The system shall make the selected profile's account association and eligibility settings available through the profile persistence model for use by the playback functionality documented in Community 1, using the account relationship defined in backend/app/models/account.py:75. | High |

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Data Capacity | Profile names shall be limited to 64 characters. | backend/app/models/account.py:69 |
| Data Capacity | Maturity-rating ceilings shall be limited to 16 characters. | backend/app/models/account.py:72 |
| Data Capacity | Language preferences shall be limited to 10 characters. | backend/app/models/account.py:74 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | A profile belongs to exactly one account and cannot be persisted without that account association. |
| BR-0.2 | Deleting an account deletes its associated profiles. |
| BR-0.3 | A profile defaults to a non-child classification, a `TV-MA` maturity ceiling, and an `en` language preference unless configured otherwise. |

### Process Flow

1. **Create Profile Record**: The system creates a profile with a generated UUID, an owning account identifier, a required profile name, and a required avatar URL.
2. **Apply Eligibility Defaults**: When optional eligibility settings are not supplied, the system persists the default child-profile classification, maturity ceiling, and language preference.
3. **Retrieve Profile Settings**: The system retrieves the profile with its account relationship so that the profile's maturity ceiling, child-profile classification, optional PIN hash, and language preference are available to playback processing.
4. **Remove Profiles with Account**: When an account is deleted, the database removes its associated profile records through the configured cascading foreign-key action.

## 12. Subscription-Based Playback Entitlement

### Business Requirement

The system shall persist each account's subscription entitlement, including its service tier, lifecycle status, billing-period boundaries, concurrent-stream allowance, and maximum playback resolution, so that playback decisions can be based on durable account-specific subscription terms.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall persist every subscription with a generated subscription identifier and a required account identifier that references the owning account, ensuring that entitlement is associated with an account. backend/app/models/account.py:51-52 | Critical |
| FR-0.2 | The system shall delete subscription records when their owning account is deleted by enforcing a foreign-key deletion action of CASCADE. backend/app/models/account.py:52 | High |
| FR-0.3 | The system shall store each subscription tier as one of BASIC, STANDARD, or PREMIUM, and shall assign STANDARD when no tier is supplied. backend/app/models/account.py:13-18; backend/app/models/account.py:53 | High |
| FR-0.4 | The system shall store each subscription status as ACTIVE, PAST_DUE, CANCELED, or INCOMPLETE, and shall assign ACTIVE when no status is supplied. backend/app/models/account.py:21-27; backend/app/models/account.py:54 | Critical |
| FR-0.5 | The system shall require a current-period start timestamp and a current-period end timestamp for every subscription so that entitlement validity can be evaluated against a defined billing period. backend/app/models/account.py:55-56 | Critical |
| FR-0.6 | The system shall persist a non-null maximum concurrent-stream allowance, defaulting to 2 streams, and a non-null maximum resolution, defaulting to 1080p, for each subscription. backend/app/models/account.py:57-58 | High |
| FR-0.7 | The system shall expose the account-to-subscription association for entitlement evaluation by related playback functionality in Community 1 through the account relationship. backend/app/models/account.py:59 | High |

### Security Gaps & Considerations (Identified in Code)

- **Unbounded Concurrent-Stream Allowance** (FR-0.6): The subscription model stores max_concurrent_streams as a required integer but does not show a database-level lower or upper bound. Invalid values such as zero or negative numbers can be persisted and may cause entitlement enforcement to deny valid playback or behave unpredictably. (`backend/app/models/account.py:57`)
- **Unvalidated Subscription Period Ordering** (FR-0.5): The model requires current_period_start and current_period_end but does not show a database-level constraint requiring the end timestamp to follow the start timestamp. An invalid period can undermine time-based entitlement evaluation. (`backend/app/models/account.py:55-56`)

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Concurrency | The system shall retain a per-subscription maximum concurrent-streams setting, with a default allowance of 2 streams. | backend/app/models/account.py:57 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | A subscription must belong to exactly one account. |
| BR-0.2 | Subscription tier values are limited to BASIC, STANDARD, and PREMIUM. |
| BR-0.3 | Subscription status values are limited to ACTIVE, PAST_DUE, CANCELED, and INCOMPLETE. |
| BR-0.4 | Deleting an account deletes its associated subscriptions. |

### Process Flow

1. **Create Subscription Entitlement**: The system creates a subscription with a generated identifier, an owning account reference, required current-period timestamps, and supplied or default tier, status, stream, and resolution values.
2. **Persist Account Association**: The system persists the subscription against the accounts table through the required account foreign key, enabling account-scoped entitlement retrieval.
3. **Evaluate Playback Terms**: The system makes the persisted status, current billing period, concurrent-stream allowance, and maximum resolution available for playback entitlement evaluation.
4. **Remove Account Entitlements**: When an account is deleted, the system removes its associated subscription records through the configured cascading foreign-key action.

## 13. Catalog Content Lookup for Playback

### Business Requirement

The system shall provide playback workflows with reliable read access to published catalog titles while preventing unpublished titles and malformed public identifiers from being treated as available content. It shall return deterministic paginated results with a total published-title count so consuming areas, including Community 1, can present and validate catalog content consistently.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall include only titles whose publication status is true when listing catalog content, using the published-title criterion defined in backend/app/repositories/catalog_repository.py:29. | Critical |
| FR-0.2 | The system shall calculate and return the total number of published titles matching the listing criterion, independent of the requested page, as implemented by the count query in backend/app/repositories/catalog_repository.py:30. | High |
| FR-0.3 | The system shall order published-title results by ascending title name and apply the caller-provided limit and offset before returning the page, as implemented in backend/app/repositories/catalog_repository.py:31-33. | High |
| FR-0.4 | The system shall return the selected published-title records together with the total count and shall report zero when the count query yields no scalar value, as implemented in backend/app/repositories/catalog_repository.py:34. | Medium |
| FR-0.5 | The system shall parse a requested public title identifier as a UUID before querying persisted content and shall treat an invalid UUID string as not found, as implemented in backend/app/repositories/catalog_repository.py:43-46. | Critical |
| FR-0.6 | The system shall return a title for an identifier only when the identifier matches and the title is published, as implemented in backend/app/repositories/catalog_repository.py:47-49. | Critical |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | Only published titles are available through catalog listing and individual lookup. |
| BR-0.2 | A malformed public title UUID is handled as unavailable content rather than causing a catalog lookup failure. |
| BR-0.3 | Published-title pages are sorted by title name in ascending order. |

### Process Flow

1. **Receive Catalog Lookup Request**: The repository receives either pagination values for a published-title listing or a public title identifier for an individual lookup.
2. **Apply Publication Eligibility**: The repository limits both listing and individual retrieval to titles marked as published.
3. **Retrieve a Published Title Page**: For a listing request, the repository counts all eligible titles, retrieves the requested name-sorted page using the supplied limit and offset, and returns the records with the total.
4. **Validate and Retrieve an Individual Title**: For an individual request, the repository first parses the public identifier as a UUID; invalid values return no title, while valid values are queried only among published titles.

## 14. Public Catalog Discovery API

### Business Requirement

The system shall provide public HTTP endpoints for discovering published streaming titles so that clients can browse a bounded, paginated catalog and retrieve an individual published title while receiving a clear not-found response when the requested title is unavailable.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall expose catalog discovery endpoints beneath the `/api/v1/catalog` route prefix and classify them under the `catalog` API tag. Cite backend/app/routers/catalog.py:13. | High |
| FR-0.2 | The system shall serve a GET `/api/v1/catalog/titles` endpoint that returns a `CatalogTitlePage` response with HTTP 200 status for a paginated collection of published streaming titles. Cite backend/app/routers/catalog.py:28 and backend/app/routers/catalog.py:41. | Critical |
| FR-0.3 | The system shall accept a `limit` query parameter defaulting to 12, reject values below 1 or above 50, and accept an `offset` query parameter defaulting to 0 while rejecting negative values. Cite backend/app/routers/catalog.py:31-32. | High |
| FR-0.4 | The system shall serve a GET `/api/v1/catalog/titles/{title_id}` endpoint that delegates title lookup using the supplied public title UUID string and returns the resulting `CatalogTitle` with HTTP 200 status when available. Cite backend/app/routers/catalog.py:44-47 and backend/app/routers/catalog.py:57-60. | Critical |
| FR-0.5 | The system shall return HTTP 404 with the detail `Title not found.` when the catalog service does not return a published title for the requested identifier. Cite backend/app/routers/catalog.py:57-59. | High |
| FR-0.6 | The system shall create the catalog service from the request database session by constructing `CatalogService(CatalogRepository(session))` through the `get_catalog_service` dependency. Cite backend/app/routers/catalog.py:16-25. | High |

### Data Contract Examples

**List Published Titles Response Type:**

```python
CatalogTitlePage
```

**Get Published Title Response Type:**

```python
CatalogTitle
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Performance | The title-list request shall cap the requested page size at 50 titles and shall not accept a limit below 1. | backend/app/routers/catalog.py:31 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | Only published titles are returned by the catalog discovery endpoints. |
| BR-0.2 | A missing or unpublished requested title is represented as HTTP 404 with the detail `Title not found.`. |
| BR-0.3 | Catalog pagination defaults to 12 titles starting at offset 0. |

### Process Flow

1. **Create the Catalog Service**: The request dependency obtains the request database session and creates a CatalogService backed by a CatalogRepository for that session.
2. **Validate and Process a Title List Request**: For a GET request to `/api/v1/catalog/titles`, the API validates the limit and offset query parameters, then invokes the catalog service with those pagination values.
3. **Return the Paginated Catalog**: The API returns the catalog service result as a `CatalogTitlePage` response with HTTP 200.
4. **Resolve an Individual Title**: For a GET request to `/api/v1/catalog/titles/{title_id}`, the API passes the supplied title identifier to the catalog service and evaluates the returned title.
5. **Respond to Missing Titles**: When the catalog service returns no title, the API stops processing and returns HTTP 404 with `Title not found.`; otherwise it returns the `CatalogTitle` response.

## 15. Authenticated Playback Request Header Setup

### Business Requirement

The system shall construct authenticated playback initialization requests with the configured demo bearer token so that protected playback-session behavior, including successful initialization and authorization rejection, can be verified consistently against the HTTP contract.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-0.1 | The system shall return an Authorization header whose value is the Bearer scheme followed by the configured demo access token for authenticated playback requests. Cite backend/tests/test_playback_initialize_api.py:22. | Critical |
| FR-0.2 | The system shall attach the authenticated header produced by the header setup capability when posting a playback initialization payload to /api/v1/playback/session/initialize. Cite backend/tests/test_playback_initialize_api.py:57. | Critical |
| FR-0.3 | The system shall return HTTP 401 when a playback initialization request is submitted without a bearer token. Cite backend/tests/test_playback_initialize_api.py:67-68. | Critical |
| FR-0.4 | The system shall return exactly session_id, playback_manifest_url, drm_license_server_url, resume_offset_sec, intro_markers, credits_marker, and heartbeat_interval_sec after a successful authenticated playback initialization. Cite backend/tests/test_playback_initialize_api.py:57-60. | High |
| FR-0.5 | The system shall return HTTP 403 with error MATURITY_RESTRICTED and the documented Profile PIN message when an authenticated profile requests TV-MA content above its maturity ceiling. Cite backend/tests/test_playback_initialize_api.py:78-80. | High |
| FR-0.6 | The system shall reject a third authenticated playback initialization after two active initializations with HTTP 403, error CONCURRENT_STREAMS_EXCEEDED, and the documented maximum-active-streams message. Cite backend/tests/test_playback_initialize_api.py:87-92. | High |

### Data Contract Examples

**Playback Initialization Request:**

```json
{
  "profile_id": "<configured demo adult profile id>",
  "content_id": "<published title id>",
  "device_info": {
    "device_id": "web-1",
    "device_type": "WEB",
    "drm_system": "WIDEVINE",
    "max_supported_resolution": "1080p",
    "supports_hdr10": false
  }
}
```

**Successful Playback Initialization Response:**

```json
{
  "session_id": "<session id>",
  "playback_manifest_url": "<playback manifest URL>",
  "drm_license_server_url": "<DRM license server URL>",
  "resume_offset_sec": "<resume offset seconds>",
  "intro_markers": {
    "skip_available": true,
    "start_sec": 120,
    "end_sec": 195
  },
  "credits_marker": "<credits marker>",
  "heartbeat_interval_sec": 5
}
```

**Maturity Restriction Response:**

```json
{
  "error": "MATURITY_RESTRICTED",
  "message": "Profile PIN required for TV-MA content."
}
```

**Concurrent Streams Restriction Response:**

```json
{
  "error": "CONCURRENT_STREAMS_EXCEEDED",
  "message": "Account has reached maximum active streams (2). Stop playback on another device to continue."
}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Capacity | The system shall limit the configured demo account subscription to a maximum of two concurrent streams and shall reject a third active initialization. | backend/tests/test_playback_initialize_api.py:33; backend/tests/test_playback_initialize_api.py:87-92 |
| Timing | The system shall provide a heartbeat interval of 5 seconds in a successful playback initialization response. | backend/tests/test_playback_initialize_api.py:61 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-0.1 | Playback initialization requires a bearer token; requests without one are unauthorized. |
| BR-0.2 | A profile may not initialize playback for content above its configured maturity ceiling. |
| BR-0.3 | An account may maintain no more than its subscription's configured number of concurrent active streams. |

### Process Flow

1. **Construct Authentication Headers**: The request helper reads the configured demo access token and creates an Authorization header using the Bearer authentication scheme.
2. **Prepare Playback Initialization Payload**: The request payload identifies the configured adult profile, a published title, and device capabilities including device identity, DRM system, resolution support, and HDR10 support.
3. **Submit Protected Initialization Request**: The client posts the payload and authentication header to the playback-session initialization endpoint.
4. **Validate Authorization and Entitlement Outcome**: The endpoint returns a successful session contract for an authorized and entitled request, returns 401 without a bearer token, and returns 403 for maturity or concurrent-stream restrictions.

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 1 | imports | backend_app_models_catalog_title | backend_app_repositories_catalog_repository | backend/app/repositories/catalog_repository.py:1 |
| Community 1 | uses | backend_app_models_catalog_title | backend_app_repositories_catalog_repository_catalogrepository | backend/app/repositories/catalog_repository.py:11 |
| Community 1 | imports | backend_app_models_catalog_title | backend_app_services_playback_service | backend/app/services/playback_service.py:1 |
| Community 1 | uses | backend_app_models_catalog_title | backend_app_services_playback_service_playbackdomainerror | backend/app/services/playback_service.py:26 |
| Community 1 | uses | backend_app_models_catalog_title | backend_app_services_playback_service_playbackservice | backend/app/services/playback_service.py:43 |
| Community 1 | imports | backend_app_models_catalog_title | backend_tests_test_playback_additional | backend/tests/test_playback_additional.py:1 |
| Community 1 | imports | backend_app_models_catalog_title | backend_tests_test_playback_heartbeat_api | backend/tests/test_playback_heartbeat_api.py:1 |
| Community 1 | imports | backend_app_models_catalog_title | backend_tests_test_playback_initialize_api | backend/tests/test_playback_initialize_api.py:1 |
| Community 1 | calls | backend_app_models_catalog_title | backend_tests_test_playback_initialize_api_test_initialize_returns_exact_maturity_error | backend/tests/test_playback_initialize_api.py:71 |
| Community 1 | imports | backend_app_models_catalog_title | backend_tests_test_playback_service | backend/tests/test_playback_service.py:1 |
| Community 1 | calls | backend_app_models_catalog_title | backend_tests_test_playback_service_test_initialize_rejects_maturity_above_profile_ceiling | backend/tests/test_playback_service.py:63 |
| Community 7 | references | backend_app_core_config_settings | backend_app_services_playback_service_playbackservice_init | backend/app/services/playback_service.py:46 |
| Community 7 | imports | backend_app_core_config_settings | backend_app_services_playback_service | backend/app/services/playback_service.py:1 |
| Community 7 | uses | backend_app_core_config_settings | backend_app_services_playback_service_playbackdomainerror | backend/app/services/playback_service.py:26 |
| Community 7 | uses | backend_app_core_config_settings | backend_app_services_playback_service_playbackservice | backend/app/services/playback_service.py:43 |
| Community 7 | imports | backend_app_core_config_settings | backend_tests_test_playback_additional | backend/tests/test_playback_additional.py:1 |
| Community 7 | calls | backend_app_core_config_settings | backend_tests_test_playback_additional_test_service_marks_movies_without_intro_and_rejects_invalid_resume_and_heartbeat | backend/tests/test_playback_additional.py:82 |
| Community 7 | calls | backend_app_core_config_settings | backend_tests_test_playback_additional_test_service_rejects_foreign_profile_inactive_subscription_and_missing_content | backend/tests/test_playback_additional.py:64 |
| Community 7 | imports | backend_app_core_config_settings | backend_tests_test_playback_service | backend/tests/test_playback_service.py:1 |
| Community 7 | calls | backend_app_core_config_settings | backend_tests_test_playback_service_test_initialize_rejects_maturity_above_profile_ceiling | backend/tests/test_playback_service.py:63 |

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-0.1 | Profile Ownership Validation | Critical | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| FR-0.2 | Active Subscription Enforcement | Critical | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| FR-0.3 | Content Availability Enforcement | Critical | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| FR-0.4 | Movie Intro Marker Handling | High | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| FR-0.5 | Resume Offset Validation | High | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| FR-0.6 | Heartbeat Session Binding | Critical | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| FR-0.7 | Initialize Request Validation | High | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| FR-0.8 | Heartbeat Telemetry Validation and Authentication | Critical | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| FR-0.9 | Catalog Input Rejection | High | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| BR-0.1 | A profile may initialize playback only under the account that owns that profile. |  | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| BR-0.2 | A canceled subscription is not eligible to initialize playback. |  | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| BR-0.3 | Only published and available titles may begin playback. |  | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| BR-0.4 | A heartbeat must remain bound to the same session, profile, and content established during initialization. |  | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| FR-0.1 | Verify Profile Ownership | Critical | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| FR-0.2 | Require Active Subscription and Published Content | Critical | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| FR-0.3 | Restrict Playback to Available Titles | High | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| FR-0.4 | Enforce Profile Maturity Ceiling | Critical | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| FR-0.5 | Create Capacity-Bound Playback Session | Critical | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| FR-0.6 | Return Resume and Playback Metadata | High | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| FR-0.7 | Validate Heartbeat Session Binding | Critical | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| BR-0.1 | Only series titles provide intro-skip availability and fixed intro markers from 120 to 195 seconds; other content types return no intro marker boundaries. |  | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| BR-0.2 | Playback initialization returns a credits marker beginning at 3120 seconds. |  | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| BR-0.3 | A heartbeat may update resume state only when the active session belongs to the authenticated account and matches the requested profile and content. |  | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| FR-0.1 | Initialize Protected Playback Sessions | Critical | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| FR-0.2 | Bind Initialization to Authenticated Account | Critical | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| FR-0.3 | Enforce Concurrent Stream Limit | Critical | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| FR-0.4 | Return Structured Initialization Domain Errors | High | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| FR-0.5 | Record Authenticated Playback Heartbeats | Critical | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| FR-0.6 | Return Structured Heartbeat Errors | High | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| FR-0.7 | Use Request-Scoped Playback Service | High | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| BR-0.1 | An account may have no more than two active playback streams; a further initialization request is denied with HTTP 403. |  | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| BR-0.2 | Playback initialization and heartbeat processing operate against the authenticated account identity. |  | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| FR-0.1 | Initialize entitled playback sessions | Critical | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| FR-0.2 | Reject maturity-restricted playback | Critical | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| FR-0.3 | Enforce concurrent stream allowance | Critical | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| FR-0.4 | Provide configured playback endpoints | High | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| FR-0.5 | Return initial viewing context | High | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| BR-0.1 | A profile with a PG maturity-rating ceiling shall not start playback of a TV-MA title. |  | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| BR-0.2 | A STANDARD entitlement configured with a maximum of two concurrent streams shall reject the third simultaneous playback start. |  | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| BR-0.3 | A newly initialized playback session shall begin with a resume offset of zero seconds. |  | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| AREA-001 | Validate Profile Ownership | Critical | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| AREA-002 | Require Active Subscription | Critical | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| AREA-003 | Restrict Playback to Published Content | Critical | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| AREA-004 | Enforce Profile Maturity Ceiling | Critical | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| AREA-005 | Reserve Concurrent Stream Capacity | High | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| AREA-006 | Return Playback Context and Markers | High | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| AREA-007 | Refresh Only Matching Playback Sessions | Critical | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| AREA-008 | Sign Manifest Access Context | High | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| BR-0.1 | A profile may start playback only when it belongs to the authenticated account. |  | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| BR-0.2 | Playback requires an active subscription and published content. |  | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| BR-0.3 | Series receive intro skipping availability with markers from 120 through 195 seconds; other content does not receive intro marker times. |  | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| BR-0.4 | All successful playback initialization responses identify credits as starting at 3120 seconds. |  | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| FR-0.1 | Structured Playback Failure Payloads | Critical | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| FR-0.2 | Profile Ownership Enforcement | Critical | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| FR-0.3 | Active Subscription and Published Content Validation | Critical | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| FR-0.4 | Maturity Restriction Enforcement | Critical | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| FR-0.5 | Session-Bound Heartbeat Authorization | Critical | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| FR-0.6 | Authorized Resume Position Persistence | High | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| FR-0.7 | Signed Playback Context Issuance | High | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| BR-0.1 | A profile is eligible for playback only when it belongs to the authenticated account. |  | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| BR-0.2 | Playback requires an active subscription and a published title. |  | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| BR-0.3 | Unknown title ratings are treated as the most restrictive rank, while an unknown profile ceiling permits no rating. |  | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| BR-0.4 | Resume position updates are permitted only for an active session that matches the authenticated account, requested profile, and requested content. |  | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| FR-0.1 | Require Bearer Authentication | Critical | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| FR-0.2 | Accept Playback Initialization Payload | High | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| FR-0.3 | Return Complete Playback Bootstrap Response | Critical | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| FR-0.4 | Provide Intro Marker and Heartbeat Values | High | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| FR-0.5 | Reject Maturity-Restricted Content | Critical | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| FR-0.6 | Enforce Concurrent Stream Limit | Critical | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| BR-0.1 | A profile whose maturity ceiling is PG shall not initialize playback for TV-MA content. |  | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| BR-0.2 | An account with a maximum of two concurrent streams shall not initialize a third active playback session. |  | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| FR-0.1 | Atomically admit playback sessions | Critical | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| FR-0.2 | Enforce account stream allowance | Critical | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| FR-0.3 | Issue bound session identities | High | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| FR-0.4 | Refresh only live sessions | Critical | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| FR-0.5 | Report live account sessions | High | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| FR-0.6 | Support process reset | Medium | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| BR-0.1 | An account may not receive an additional playback session when its live-session total meets its supplied simultaneous-stream allowance. |  | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| BR-0.2 | Expired sessions do not consume stream capacity and cannot be refreshed. |  | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| BR-0.3 | A successful refresh preserves the session's account, profile, and content authorization bindings while extending its expiry. |  | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| FR-0.1 | Create the configured demo account | Critical | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| FR-0.2 | Provision an active Standard subscription | Critical | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| FR-0.3 | Provision the configured Adult profile | High | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| FR-0.4 | Persist entitlement before verification | Critical | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| FR-0.5 | Support maturity-restriction verification | High | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| BR-0.1 | A demo entitlement is valid only while its subscription status is ACTIVE and its current period has not expired. |  | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| BR-0.2 | Content above the configured profile maturity ceiling requires a maturity restriction response rather than successful playback initialization. |  | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| BR-0.3 | The account may maintain no more than two active playback streams at one time. |  | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| FR-0.1 | Scope Resume Positions by Account, Profile, and Content | Critical | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |
| FR-0.2 | Return Default Position for New Playback | High | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |
| FR-0.3 | Persist Valid Resume Positions | Critical | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |
| FR-0.4 | Reject Negative Resume Positions | High | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |
| FR-0.5 | Clear Stored Resume Positions | Medium | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |
| BR-0.1 | A resume offset must be zero or greater. |  | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |
| BR-0.2 | When no stored position exists for the requested account, profile, and content combination, playback begins at zero seconds. |  | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |
| FR-0.1 | Persist Account-Scoped Profiles | Critical | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| FR-0.2 | Assign Unique Profile Identifiers | High | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| FR-0.3 | Store Profile Identity and Avatar Settings | High | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| FR-0.4 | Maintain Child Profile Classification | High | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| FR-0.5 | Maintain Maturity Eligibility Ceiling | Critical | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| FR-0.6 | Support Optional Profile PIN Protection | High | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| FR-0.7 | Apply Profile Language Preference | Medium | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| FR-0.8 | Provide Profile Settings to Playback Eligibility Processing | High | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| BR-0.1 | A profile belongs to exactly one account and cannot be persisted without that account association. |  | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| BR-0.2 | Deleting an account deletes its associated profiles. |  | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| BR-0.3 | A profile defaults to a non-child classification, a `TV-MA` maturity ceiling, and an `en` language preference unless configured otherwise. |  | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| FR-0.1 | Persist Account-Owned Subscription | Critical | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| FR-0.2 | Delete Entitlements with Account | High | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| FR-0.3 | Classify Subscription Tier | High | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| FR-0.4 | Track Entitlement Status | Critical | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| FR-0.5 | Record Subscription Period | Critical | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| FR-0.6 | Store Playback Allowances | High | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| FR-0.7 | Provide Subscription Data to Playback | High | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| BR-0.1 | A subscription must belong to exactly one account. |  | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| BR-0.2 | Subscription tier values are limited to BASIC, STANDARD, and PREMIUM. |  | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| BR-0.3 | Subscription status values are limited to ACTIVE, PAST_DUE, CANCELED, and INCOMPLETE. |  | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| BR-0.4 | Deleting an account deletes its associated subscriptions. |  | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| FR-0.1 | Restrict Catalog Listings to Published Titles | Critical | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| FR-0.2 | Return Published Title Count | High | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| FR-0.3 | Provide Deterministic Paginated Results | High | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| FR-0.4 | Return Page Results with a Safe Count Default | Medium | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| FR-0.5 | Validate Public Title Identifiers | Critical | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| FR-0.6 | Restrict Single-Title Lookup to Published Content | Critical | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| BR-0.1 | Only published titles are available through catalog listing and individual lookup. |  | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| BR-0.2 | A malformed public title UUID is handled as unavailable content rather than causing a catalog lookup failure. |  | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| BR-0.3 | Published-title pages are sorted by title name in ascending order. |  | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| FR-0.1 | Expose Catalog Discovery Routes | High | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| FR-0.2 | List Published Titles | Critical | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| FR-0.3 | Validate Pagination Parameters | High | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| FR-0.4 | Retrieve an Individual Published Title | Critical | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| FR-0.5 | Return a Consistent Missing-Title Response | High | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| FR-0.6 | Use a Request-Scoped Catalog Service | High | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| BR-0.1 | Only published titles are returned by the catalog discovery endpoints. |  | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| BR-0.2 | A missing or unpublished requested title is represented as HTTP 404 with the detail `Title not found.`. |  | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| BR-0.3 | Catalog pagination defaults to 12 titles starting at offset 0. |  | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| FR-0.1 | Build Configured Bearer Authorization Header | Critical | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
| FR-0.2 | Submit Authenticated Initialization Request | Critical | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
| FR-0.3 | Reject Unauthenticated Initialization | Critical | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
| FR-0.4 | Return the Successful Playback Session Contract | High | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
| FR-0.5 | Preserve Maturity Restriction Response | High | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
| FR-0.6 | Enforce Active Stream Limit | High | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
| BR-0.1 | Playback initialization requires a bearer token; requests without one are unauthorized. |  | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
| BR-0.2 | A profile may not initialize playback for content above its configured maturity ceiling. |  | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
| BR-0.3 | An account may maintain no more than its subscription's configured number of concurrent active streams. |  | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| backend_tests_test_playback_additional | backend/tests/test_playback_additional.py | 1 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| backend_app_services_playback_service_playbackservice | backend/app/services/playback_service.py | 43 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| backend_app_routers_playback | backend/app/routers/playback.py | 1 | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| backend_tests_test_playback_service | backend/tests/test_playback_service.py | 1 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| backend_app_services_playback_service | backend/app/services/playback_service.py | 1 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| backend_app_services_playback_service_playbackdomainerror | backend/app/services/playback_service.py | 26 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| backend_tests_test_playback_initialize_api | backend/tests/test_playback_initialize_api.py | 1 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| backend_app_services_session_store_sessionstore | backend/app/services/session_store.py | 24 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| backend_tests_test_playback_initialize_api_seed_demo_entitlement | backend/tests/test_playback_initialize_api.py | 25 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| backend_app_services_resume_store_resumestore | backend/app/services/resume_store.py | 7 | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |
| backend_app_models_account_profile | backend/app/models/account.py | 62 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| backend_app_models_account_subscription | backend/app/models/account.py | 46 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| backend_app_repositories_catalog_repository_catalogrepository | backend/app/repositories/catalog_repository.py | 11 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| backend_app_routers_catalog | backend/app/routers/catalog.py | 1 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| backend_tests_test_playback_initialize_api_headers | backend/tests/test_playback_initialize_api.py | 16 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
