# Community 2

## Contents

- [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions)
- [2. Catalog Title Data Contract](#2-catalog-title-data-contract)
- [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management)
- [4. Catalog Service Request Integration](#4-catalog-service-request-integration)
- [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation)
- [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition)
- [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow)
- [8. Catalog Route Registration](#8-catalog-route-registration)
- [9. Application Router Hosting](#9-application-router-hosting)
- [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards)
- [11. Catalog Page Fetching](#11-catalog-page-fetching)
- [12. Catalog Page Rendering](#12-catalog-page-rendering)
- [13. Catalog API Response Handling](#13-catalog-api-response-handling)
- [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification)
- [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching)
- [Related topics](#related-topics)
- [Slice relationships](#slice-relationships)
- [Area flow](#area-flow)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

This area owns the frontend catalog browsing experience, including typed catalog data, API retrieval, loading state management, and title presentation. It shall make catalog titles available through reusable UI components and route users from catalog entries to their selected destinations. It also owns the application routing and page composition required to expose the catalog experience.

### Slice relationships

```mermaid
flowchart TD
  frontend_src_api_catalog["catalog.ts"] -->|contains| frontend_src_api_catalog_fetchcatalogtitle["fetchCatalogTitle#40;#41;"]
  frontend_src_api_catalog["catalog.ts"] -->|contains| frontend_src_api_catalog_fetchcatalogtitles["fetchCatalogTitles#40;#41;"]
  frontend_src_api_catalog["catalog.ts"] -->|contains| frontend_src_api_catalog_request["request#40;#41;"]
  frontend_src_api_catalog["catalog.ts"] -->|imports_from| frontend_src_types["types.ts"]
  frontend_src_api_catalog["catalog.ts"] -->|imports| frontend_src_types_catalogtitle["CatalogTitle"]
  frontend_src_api_catalog["catalog.ts"] -->|imports| frontend_src_types_catalogtitlepage["frontend_src_types_catalogtitlepage"]
  frontend_src_api_catalog["catalog.ts"] -->|imports_from| frontend_src_hooks_usecatalog["useCatalog.ts"]
  frontend_src_api_catalog_request["request#40;#41;"] -->|calls| frontend_src_api_catalog_fetchcatalogtitle["fetchCatalogTitle#40;#41;"]
  frontend_src_api_catalog_request["request#40;#41;"] -->|calls| frontend_src_api_catalog_fetchcatalogtitles["fetchCatalogTitles#40;#41;"]
  frontend_src_api_catalog_fetchcatalogtitles["fetchCatalogTitles#40;#41;"] -->|imports| frontend_src_hooks_usecatalog["useCatalog.ts"]
  frontend_src_api_catalog_fetchcatalogtitles["fetchCatalogTitles#40;#41;"] -->|calls| frontend_src_hooks_usecatalog_usecatalog["useCatalog#40;#41;"]
  frontend_src_app["App.tsx"] -->|contains| frontend_src_app_app["frontend_src_app_app"]
  frontend_src_app["App.tsx"] -->|contains| frontend_src_app_routedapp["frontend_src_app_routedapp"]
  frontend_src_app["App.tsx"] -->|imports_from| frontend_src_routes["routes.tsx"]
  frontend_src_app["App.tsx"] -->|imports| frontend_src_routes_routes["frontend_src_routes_routes"]
  frontend_src_app["App.tsx"] -->|imports_from| frontend_src_main["frontend_src_main"]
  frontend_src_app_app["frontend_src_app_app"] -->|imports| frontend_src_main["frontend_src_main"]
  frontend_src_components_catalog_catalograil["CatalogRail.tsx"] -->|contains| frontend_src_components_catalog_catalograil_catalograil["frontend_src_components_catalog_catalograil_catalograil"]
  frontend_src_components_catalog_catalograil["CatalogRail.tsx"] -->|contains| frontend_src_components_catalog_catalograil_catalograilprops["frontend_src_components_catalog_catalograil_catalograilprops"]
  frontend_src_components_catalog_catalograil["CatalogRail.tsx"] -->|imports_from| frontend_src_components_catalog_titlecard["TitleCard.tsx"]
  frontend_src_components_catalog_catalograil["CatalogRail.tsx"] -->|imports| frontend_src_components_catalog_titlecard_titlecard["frontend_src_components_catalog_titlecard_titlecard"]
  frontend_src_components_catalog_catalograil["CatalogRail.tsx"] -->|imports_from| frontend_src_types["types.ts"]
  frontend_src_components_catalog_catalograil["CatalogRail.tsx"] -->|imports| frontend_src_types_catalogtitle["CatalogTitle"]
  frontend_src_components_catalog_catalograil["CatalogRail.tsx"] -->|imports_from| frontend_src_pages_catalogpage["CatalogPage.tsx"]
```

### Area flow

```mermaid
flowchart TD
  frontend_src_app --> frontend_src_routes
  frontend_src_routes --> frontend_src_pages_catalogpage
  frontend_src_pages_catalogpage --> frontend_src_pages_catalogpage_catalogpage
  frontend_src_pages_catalogpage_catalogpage --> frontend_src_hooks_usecatalog_usecatalog
  frontend_src_hooks_usecatalog --> frontend_src_hooks_usecatalog_usecatalog
  frontend_src_hooks_usecatalog_usecatalog --> frontend_src_api_catalog_fetchcatalogtitles
  frontend_src_api_catalog --> frontend_src_api_catalog_request
  frontend_src_api_catalog --> frontend_src_api_catalog_fetchcatalogtitles
  frontend_src_api_catalog --> frontend_src_api_catalog_fetchcatalogtitle
  frontend_src_pages_catalogpage --> frontend_src_components_catalog_catalograil
  frontend_src_components_catalog_catalograil --> frontend_src_components_catalog_titlecard
  frontend_src_types --> frontend_src_types_catalogtitle
```

## 1. Catalog Content Type Definitions

### Business Requirement

The system shall define shared TypeScript contracts for catalog discovery and playback operations so that catalog titles, device capabilities, playback initialization, active sessions, heartbeat telemetry, and stream-control responses use consistent field names and value types across the frontend, including the playback capabilities described in Community 0.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall classify each catalog title as either `MOVIE` or `SERIES` through the `ContentType` union used by `CatalogTitle.content_type`, preventing unsupported content classifications in frontend catalog data. frontend/src/types.ts:1-5 | High |
| FR-2.2 | The system shall represent a catalog title with its identifier, classification, descriptive metadata, portrait and landscape artwork URLs, optional trailer manifest URL, genres, cast members, and directors through the `CatalogTitle` interface. frontend/src/types.ts:3-15 | High |
| FR-2.3 | The system shall represent catalog result pages as an `items` collection of `CatalogTitle` records together with a numeric `total` result count through `CatalogTitlePage`. frontend/src/types.ts:17-20 | High |
| FR-2.4 | The system shall submit a playback initialization request containing the selected profile identifier, content identifier, and device capability information through `PlaybackInitializeRequest`. frontend/src/types.ts:30-34 | Critical |
| FR-2.5 | The system shall represent the playback device identifier, device type, DRM system, maximum supported resolution, and HDR10 support state through `DeviceInfo` when initializing playback. frontend/src/types.ts:22-28 | High |
| FR-2.6 | The system shall represent an initialized playback session with session identity, playback manifest URL, DRM license server URL, resume offset, intro and credits markers, and heartbeat interval through `PlaybackSession`. frontend/src/types.ts:36-45 | Critical |
| FR-2.7 | The system shall report session, profile, and content identifiers together with playback position, buffered duration, bitrate, dropped-frame delta, and rebuffer-event delta through `PlaybackHeartbeatRequest`. frontend/src/types.ts:47-56 | Critical |
| FR-2.8 | The system shall consume a playback heartbeat response only when its status is `ACK` and shall use `terminate_stream` to represent whether the active stream must be terminated. frontend/src/types.ts:58-61 | Critical |

### Data Contract Examples

**Playback Initialize Request:**

```json
{
  "profile_id": "string",
  "content_id": "string",
  "device_info": {
    "device_id": "string",
    "device_type": "string",
    "drm_system": "string",
    "max_supported_resolution": "string",
    "supports_hdr10": true
  }
}
```

**Playback Session Response:**

```json
{
  "session_id": "string",
  "playback_manifest_url": "string",
  "drm_license_server_url": "string",
  "resume_offset_sec": 0,
  "intro_markers": {
    "skip_available": true,
    "start_sec": null,
    "end_sec": null
  },
  "credits_marker": {
    "start_sec": 0
  },
  "heartbeat_interval_sec": 0
}
```

**Playback Heartbeat Request:**

```json
{
  "session_id": "string",
  "profile_id": "string",
  "content_id": "string",
  "current_position_sec": 0,
  "buffered_duration_sec": 0,
  "current_bitrate_kbps": 0,
  "dropped_frames_delta": 0,
  "rebuffer_events_delta": 0
}
```

**Playback Heartbeat Response:**

```json
{
  "status": "ACK",
  "terminate_stream": false
}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | A catalog title content type is restricted to `MOVIE` or `SERIES`. |
| BR-2.2 | A catalog title trailer manifest URL may be null. |
| BR-2.3 | A playback heartbeat response status is restricted to `ACK`. |

### Process Flow

1. **Load Catalog Results**: The frontend receives a catalog page containing `items` and `total`, then uses each `CatalogTitle` record to present catalog metadata and available artwork.
2. **Prepare Device Context**: Before playback initialization, the frontend assembles the selected profile and content identifiers with device DRM, resolution, and HDR10 capability information.
3. **Initialize Playback Session**: The frontend consumes the playback session details, including manifest and license server URLs, resume position, skip markers, credits marker, and heartbeat interval.
4. **Send Playback Telemetry**: During playback, the frontend submits heartbeat telemetry containing current position, buffering, bitrate, dropped-frame, and rebuffer-event measurements.
5. **Honor Stream Control**: After a heartbeat response is received, the frontend evaluates `terminate_stream` to determine whether the active stream must end.

## 2. Catalog Title Data Contract

### Business Requirement

The system shall provide a consistent catalog-title data contract so that catalog and playback user interfaces can identify a title, present its descriptive and promotional metadata, and distinguish supported content categories without requiring consumers to infer field names or optionality.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall represent each catalog title with a string title identifier in the `title_id` field so consuming components can reference the selected title consistently. Cite frontend/src/types.ts:4. | Critical |
| FR-2.2 | The system shall classify each catalog title as either `MOVIE` or `SERIES` through the `content_type` field, using the declared `ContentType` union. Cite frontend/src/types.ts:1 and frontend/src/types.ts:5. | High |
| FR-2.3 | The system shall provide a title name, synopsis, release year, and maturity rating for each catalog title through the `name`, `synopsis`, `release_year`, and `maturity_rating` fields. Cite frontend/src/types.ts:6-9. | High |
| FR-2.4 | The system shall provide separate portrait and landscape poster URLs for each catalog title through `poster_portrait_url` and `poster_landscape_url` so consumers can render artwork appropriate to their presentation layout. Cite frontend/src/types.ts:10-11. | High |
| FR-2.5 | The system shall represent a trailer manifest URL when one is available and shall allow its absence by accepting `null` in `trailer_manifest_url`. Cite frontend/src/types.ts:12. | Medium |
| FR-2.6 | The system shall provide genre, cast-member, and director collections as string arrays through `genres`, `cast_members`, and `directors` for title discovery and detail presentation. Cite frontend/src/types.ts:13-15. | Medium |

### Data Contract Examples

**Catalog Title Payload:**

```json
{
  "title_id": "title-123",
  "content_type": "MOVIE",
  "name": "Example Title",
  "synopsis": "Example synopsis",
  "release_year": 2025,
  "maturity_rating": "PG-13",
  "poster_portrait_url": "https://example.invalid/poster-portrait.jpg",
  "poster_landscape_url": "https://example.invalid/poster-landscape.jpg",
  "trailer_manifest_url": null,
  "genres": ["Drama"],
  "cast_members": ["Example Performer"],
  "directors": ["Example Director"]
}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | A catalog title's content type must be either `MOVIE` or `SERIES`. |
| BR-2.2 | A catalog title may have no trailer manifest, represented by a `null` `trailer_manifest_url`. |

### Process Flow

1. **Receive Title Metadata**: The system receives a catalog-title payload containing the title identifier, content classification, descriptive metadata, artwork URLs, trailer availability, and credit collections.
2. **Validate Title Shape**: The system validates that required title fields conform to the Catalog Title contract and that `content_type` uses a supported value while `trailer_manifest_url` is either a string or `null`.
3. **Render Catalog Information**: The system supplies the validated title metadata to consuming catalog or playback presentation components so they can display title information, artwork, genres, and credits.
4. **Handle Trailer Availability**: The system exposes the trailer manifest only when `trailer_manifest_url` contains a URL and treats a `null` value as no trailer being available.

## 3. Catalog Data Loading State Management

### Business Requirement

The system shall load public catalog titles for presentation workflows and provide callers with a consistent representation of available titles, total result count, loading status, load failures, and a user-initiated retry action so that catalog-dependent screens can render reliable loading, success, and error states.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall request catalog titles using the current limit value whenever the catalog-loading effect runs. frontend/src/hooks/useCatalog.ts:26 | High |
| FR-2.2 | The system shall store the returned page items as catalog titles and store the returned page total as the total result count after a successful catalog request. frontend/src/hooks/useCatalog.ts:29-30 | High |
| FR-2.3 | The system shall set loading to true before starting a catalog request and shall set loading to false after that request settles while the consumer remains active. frontend/src/hooks/useCatalog.ts:23, frontend/src/hooks/useCatalog.ts:36-38 | High |
| FR-2.4 | The system shall clear the current catalog error before each new catalog request so that a prior failure does not remain represented during a subsequent load attempt. frontend/src/hooks/useCatalog.ts:24 | Medium |
| FR-2.5 | The system shall expose the message from an Error failure reason, or the fallback message "Unable to load the catalog.", when catalog loading fails while the consumer remains active. frontend/src/hooks/useCatalog.ts:32-34 | High |
| FR-2.6 | The system shall provide a retry action that increments the load attempt state, causing the catalog-loading effect to run again. frontend/src/hooks/useCatalog.ts:19, frontend/src/hooks/useCatalog.ts:44 | Medium |
| FR-2.7 | The system shall prevent catalog titles, totals, errors, and loading state from being updated after effect cleanup by marking the consumer inactive and checking that state before each update. frontend/src/hooks/useCatalog.ts:22, frontend/src/hooks/useCatalog.ts:28-30, frontend/src/hooks/useCatalog.ts:33-34, frontend/src/hooks/useCatalog.ts:37-38, frontend/src/hooks/useCatalog.ts:42-43 | High |
| FR-2.8 | The system shall return catalog titles, total count, loading status, error status, and the retry action together to callers, including consumers in Community 0. frontend/src/hooks/useCatalog.ts:46 | High |

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Capacity | The system shall request 12 catalog titles by default when no limit is supplied to the catalog-loading capability. | frontend/src/hooks/useCatalog.ts:13 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | A catalog load result shall be applied only while the consumer remains active. |
| BR-2.2 | A non-Error failure reason shall be represented by the fallback catalog-load error message. |

### Process Flow

1. **Initialize Catalog State**: The capability initializes an empty title collection, a zero total, loading enabled, no error, and a zero-valued load attempt state.
2. **Start Catalog Request**: When the effect runs for the current limit or load attempt, it marks the consumer active, enables loading, clears any prior error, and requests catalog titles.
3. **Apply Successful Result**: When the request succeeds and the consumer remains active, the capability stores the returned title items and total count.
4. **Represent Failure or Completion**: When the request fails and the consumer remains active, the capability records an error message; after either success or failure, it disables loading while the consumer remains active.
5. **Retry or Clean Up**: A caller can invoke retry to trigger another load attempt, while cleanup marks the consumer inactive so that a settled request cannot update state afterward.

## 4. Catalog Service Request Integration

### Business Requirement

The system shall provide a frontend integration for retrieving public catalog title listings and individual published titles from the configured API service, so that consuming user interfaces, including Community 0, can render catalog information while receiving actionable errors when catalog requests fail.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall prepend the VITE_API_URL environment value to every catalog API request and shall use an empty base URL when that value is not configured. frontend/src/api/catalog.ts:3 | High |
| FR-2.2 | The system shall request public catalog titles from /api/v1/catalog/titles with limit and offset query parameters, defaulting limit to 12 and offset to 0 when callers do not provide values. frontend/src/api/catalog.ts:16-17 | High |
| FR-2.3 | The system shall parse a successful catalog-title listing response as a CatalogTitlePage and return it to the caller. frontend/src/api/catalog.ts:17 | High |
| FR-2.4 | The system shall request an individual published catalog title from /api/v1/catalog/titles/{titleId} and return the successful response as a CatalogTitle. frontend/src/api/catalog.ts:21-22 | High |
| FR-2.5 | The system shall reject unsuccessful catalog API responses by reading the JSON error detail when available and throwing an Error with that detail, or with the fallback message "Catalog request failed." when no readable detail is available. frontend/src/api/catalog.ts:8-10 | Critical |
| FR-2.6 | The system shall route both catalog listing and individual-title retrieval through the shared request function so that successful JSON parsing and unsuccessful-response handling are applied consistently. frontend/src/api/catalog.ts:6-13, frontend/src/api/catalog.ts:17, frontend/src/api/catalog.ts:22 | Medium |

### Security Gaps & Considerations (Identified in Code)

- **Unencoded Title Identifier Alters Request Path** (FR-2.4): The titleId value is interpolated directly into the request URL without URL encoding. A value containing reserved characters such as /, ?, or # can alter the requested path or query portion rather than being transmitted as one title identifier. (`frontend/src/api/catalog.ts:22`)

### Data Contract Examples

**Catalog API Error JSON:**

```json
{"detail":"Catalog request failed."}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | Catalog title listing requests default to a limit of 12 titles and an offset of 0. |
| BR-2.2 | Only successful HTTP responses are parsed and returned as catalog data; unsuccessful responses are surfaced as errors. |
| BR-2.3 | Individual-title retrieval targets the published-title endpoint. |

### Process Flow

1. **Resolve Service Address**: The frontend resolves the catalog service base address from VITE_API_URL, using a relative request address when no base value is configured.
2. **Build Catalog Request**: For a listing, the frontend builds a titles request with limit and offset values; for one title, it builds a title-specific request using the supplied title identifier.
3. **Execute Request**: The shared request function sends the constructed URL through fetch.
4. **Handle Successful Response**: When the HTTP response is successful, the frontend parses its JSON content and returns the result to the requesting interface.
5. **Handle Failed Response**: When the HTTP response is unsuccessful, the frontend attempts to read a detail value from the JSON response and throws an error using that detail or the catalog failure fallback message.

## 5. Catalog Rail Title Presentation

### Business Requirement

The system shall present a curated catalog rail that gives users a clearly identified “Now showing” collection and renders one discovery card for each supplied catalog title, so users can browse the available selection consistently.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall render the catalog collection within a section element identified by the "catalog-rail" styling class. Cite frontend/src/components/catalog/CatalogRail.tsx:9. | High |
| FR-2.2 | The system shall associate the catalog section with the "catalog-heading" accessible label by setting aria-labelledby to "catalog-heading". Cite frontend/src/components/catalog/CatalogRail.tsx:9. | High |
| FR-2.3 | The system shall display the curated collection eyebrow text "CURATED FOR THE NIGHT", the collection heading "Now showing", and the descriptive section note for the catalog rail. Cite frontend/src/components/catalog/CatalogRail.tsx:12-15. | Medium |
| FR-2.4 | The system shall iterate over the supplied titles collection and render a TitleCard for every CatalogTitle value. Cite frontend/src/components/catalog/CatalogRail.tsx:17. | Critical |
| FR-2.5 | The system shall use each title's title_id as the TitleCard key when rendering the catalog collection, preserving item identity across updates. Cite frontend/src/components/catalog/CatalogRail.tsx:17. | High |

### Data Contract Examples

**Catalog Rail Properties:**

```typescript
interface CatalogRailProps {
  titles: CatalogTitle[];
}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | The catalog rail shall use the fixed user-facing collection labels "CURATED FOR THE NIGHT" and "Now showing". |
| BR-2.2 | Each rendered title card shall be identified by the supplied CatalogTitle title_id. |

### Process Flow

1. **Receive catalog titles**: The component receives a titles property containing an array of CatalogTitle values.
2. **Render collection context**: The component renders the catalog section, its accessible heading association, the curated eyebrow, the “Now showing” heading, and the collection note.
3. **Render discovery cards**: The component maps each supplied title to a TitleCard and assigns the title_id value as that card's key.

## 6. Catalog Browsing Page Composition

### Business Requirement

The system shall present the public catalog home as an accessible browsing experience that communicates the collection identity, displays the current title count, and provides clear loading, unavailable, empty, and populated states so visitors can understand catalog availability and continue browsing or recover from a failed catalog load.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall obtain catalog titles, total count, loading status, error text, and a retry action from the catalog hook before rendering the catalog page state. frontend/src/pages/CatalogPage.tsx:6 | Critical |
| FR-2.2 | The system shall render the public catalog hero content and shall display the total selected-title count when loading is complete, or an em dash while the catalog is loading. frontend/src/pages/CatalogPage.tsx:10-18 | High |
| FR-2.3 | The system shall provide an in-page Explore the collection link targeting the catalog heading and shall hide its decorative arrow from assistive technologies. frontend/src/pages/CatalogPage.tsx:16 | High |
| FR-2.4 | The system shall display an aria-live loading section with four non-semantic skeleton title cards while catalog loading is active. frontend/src/pages/CatalogPage.tsx:21-25 | High |
| FR-2.5 | The system shall display a catalog-unavailable alert containing the returned error text and shall invoke the supplied retry action when the visitor selects Try again. frontend/src/pages/CatalogPage.tsx:27-31 | Critical |
| FR-2.6 | The system shall display an accessible empty-collection message when loading is complete, no error exists, and the titles collection is empty; otherwise, when titles are available under those conditions, it shall render CatalogRail with the available titles. frontend/src/pages/CatalogPage.tsx:32-35 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | The selected-title count shall remain unavailable while catalog loading is active. |
| BR-2.2 | The empty-collection state and populated catalog rail shall be shown only after loading completes and only when no catalog error is present. |

### Process Flow

1. **Initialize Catalog State**: The page obtains titles, total, loading, error, and retry values from the catalog hook.
2. **Render Collection Context**: The page renders the catalog hero, collection messaging, navigation link, and either the current title total or a loading placeholder.
3. **Communicate Loading Progress**: While loading is active, the page presents a polite live-region status and four visual skeleton cards.
4. **Recover From Catalog Failure**: When an error is available, the page presents an alert with the error text and lets the visitor trigger the supplied retry action.
5. **Present Catalog Result**: After loading completes without an error, the page presents either the empty-collection message or the CatalogRail populated with available titles.

## 7. Paginated Catalog Retrieval Workflow

### Business Requirement

The system shall retrieve public catalog titles in configurable page sizes, expose the retrieved titles and total available count, and represent loading, failure, and retry states so that consuming user interfaces can present catalog content reliably without managing asynchronous request state themselves.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall request catalog titles using the supplied limit value, defaulting the limit to 12 when no value is provided, as implemented by fetchCatalogTitles(limit) in frontend/src/hooks/useCatalog.ts:15 and frontend/src/hooks/useCatalog.ts:29. | High |
| FR-2.2 | The system shall set loading to true before each catalog retrieval and shall set loading to false after the request settles, as implemented by setLoading(true) in frontend/src/hooks/useCatalog.ts:26 and setLoading(false) in frontend/src/hooks/useCatalog.ts:44-46. | High |
| FR-2.3 | The system shall publish the retrieved page items as titles and the retrieved page total as total when the retrieval succeeds and the requesting component remains active, as implemented by setTitles(page.items) and setTotal(page.total) in frontend/src/hooks/useCatalog.ts:32-33. | High |
| FR-2.4 | The system shall clear any prior error before starting a catalog retrieval and shall expose the Error message for Error failures or the fallback message "Unable to load the catalog." for non-Error failures, as implemented in frontend/src/hooks/useCatalog.ts:27 and frontend/src/hooks/useCatalog.ts:37. | High |
| FR-2.5 | The system shall provide a retry operation that causes the catalog retrieval effect to run again by incrementing the attempt state used in the effect dependencies, as implemented in frontend/src/hooks/useCatalog.ts:22 and frontend/src/hooks/useCatalog.ts:50. | Medium |
| FR-2.6 | The system shall avoid publishing catalog results, failures, or loading completion after the consuming component has been disposed by checking active before each state update and setting active to false during cleanup, as implemented in frontend/src/hooks/useCatalog.ts:30-34, frontend/src/hooks/useCatalog.ts:36-39, and frontend/src/hooks/useCatalog.ts:42-50. | High |

### Data Contract Examples

**Catalog Page Result:**

```json
{
  "items": [],
  "total": 0
}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Capacity | The catalog retrieval workflow shall use a default page limit of 12 titles when the caller does not provide a limit. | frontend/src/hooks/useCatalog.ts:15 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | A successful catalog retrieval replaces the currently exposed titles and total with the latest returned page values. |
| BR-2.2 | A retry initiates a new retrieval attempt without requiring the consumer to change the requested limit. |
| BR-2.3 | State from a completed request shall be discarded when the consumer is no longer active. |

### Process Flow

1. **Initialize Retrieval State**: The workflow initializes with an empty titles collection, a total of zero, loading enabled, and no error before the catalog request completes.
2. **Request the Catalog Page**: The workflow clears any previous error, marks the request as loading, and calls the catalog title retrieval operation with the configured limit.
3. **Apply a Successful Page**: When the request succeeds while the consumer remains active, the workflow stores the returned items as titles and stores the returned total.
4. **Expose Failure and Completion**: When the request fails while the consumer remains active, the workflow exposes an error message; when the request settles, it clears the loading state.
5. **Retry or Dispose**: A consumer may invoke retry to initiate another request, while disposal marks the workflow inactive so later asynchronous completion cannot update exposed state.

## 8. Catalog Route Registration

### Business Requirement

The system shall expose stable public client-side entry points for catalog discovery and title playback so that users can access the catalog at the application root and open playback for a selected title through a title-specific URL. The route registration shall render the appropriate page component for each supported URL, providing the navigation boundary between catalog activity and the playback capability documented in Community 0.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall register the root path '/' as a public route that renders CatalogPage, as defined by the route object in frontend/src/routes.tsx:5. | Critical |
| FR-2.2 | The system shall register '/titles/:titleId' as a public route that renders PlaybackPage, as defined by the route object in frontend/src/routes.tsx:6. | Critical |
| FR-2.3 | The system shall retain ':titleId' as the dynamic path segment in the playback route so that a title-specific URL can select the playback page context, as defined in frontend/src/routes.tsx:6. | High |
| FR-2.4 | The system shall use the imported CatalogPage component as the rendered element for the catalog route, as shown by the CatalogPage import in frontend/src/routes.tsx:1 and its use in frontend/src/routes.tsx:5. | High |
| FR-2.5 | The system shall use the imported PlaybackPage component as the rendered element for the title playback route, as shown by the PlaybackPage import in frontend/src/routes.tsx:2 and its use in frontend/src/routes.tsx:6. | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | The catalog is available at the root URL '/'. |
| BR-2.2 | Playback URLs shall follow the '/titles/:titleId' pattern. |

### Process Flow

1. **Load Route Definitions**: The application loads the exported routes collection containing the public catalog and title playback route definitions from frontend/src/routes.tsx:4.
2. **Resolve Catalog Navigation**: When the current client-side URL is '/', route resolution selects the route declared in frontend/src/routes.tsx:5.
3. **Render Catalog Page**: The resolved root route renders CatalogPage as specified in frontend/src/routes.tsx:5.
4. **Resolve Title Playback Navigation**: When the current client-side URL matches '/titles/:titleId', route resolution selects the playback route declared in frontend/src/routes.tsx:6.
5. **Render Playback Page**: The resolved title route renders PlaybackPage as specified in frontend/src/routes.tsx:6, entering the playback capability described in Community 0.

## 9. Application Router Hosting

### Business Requirement

The system shall host the client-side application within a single browser router, render the catalog shell around the active route, and provide persistent branded navigation so that users can return to the Lantern catalog home and retain consistent application context while navigating views.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall wrap the routed application in a BrowserRouter so that client-side route resolution and browser navigation are available throughout the application. frontend/src/App.tsx:18 | Critical |
| FR-2.2 | The system shall render the route configuration through useRoutes(routes) so that the active client-side location selects the applicable view, including views supplied by Community 0. frontend/src/App.tsx:13 | Critical |
| FR-2.3 | The system shall render a site header containing the Lantern wordmark and the catalog positioning note around the active route content. frontend/src/App.tsx:8-11 | High |
| FR-2.4 | The system shall provide an accessible wordmark link targeting the root path with the accessible name "Lantern catalog home" so that users can navigate back to the catalog home. frontend/src/App.tsx:9 | High |
| FR-2.5 | The system shall render the Lantern footer after the active route content so that the application presents consistent collection attribution across routed views. frontend/src/App.tsx:14 | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | The application shall provide one browser-router boundary for the routed application. |
| BR-2.2 | The catalog-home wordmark shall target the root path. |

### Process Flow

1. **Initialize router context**: The App component renders BrowserRouter around RoutedApp, establishing browser-based navigation context for the application.
2. **Render application shell**: RoutedApp renders the persistent site header, including the accessible Lantern catalog-home wordmark and collection note.
3. **Select active route view**: RoutedApp invokes useRoutes with the imported routes configuration to render the view matching the current client-side location.
4. **Complete shell rendering**: RoutedApp renders the persistent Lantern footer after the active route content.

## 10. Selectable Catalog Title Cards

### Business Requirement

The system shall present each catalog title as a selectable, image-led card that communicates the title’s identity and key metadata, provides accessible text alternatives, and navigates the user to the corresponding title detail route so that users can discover and select catalog content efficiently.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall render each catalog title within a semantic article containing a selectable link, allowing the entire card to act as the title-selection control. frontend/src/components/catalog/TitleCard.tsx:11-12 | High |
| FR-2.2 | The system shall navigate a user who selects a title card to the title-specific route formed as `/titles/{title_id}`. frontend/src/components/catalog/TitleCard.tsx:12 | Critical |
| FR-2.3 | The system shall provide an accessible link label in the form `View {title.name}` and an image alternative in the form `{title.name} poster` so that assistive technologies can identify the selectable title and its poster. frontend/src/components/catalog/TitleCard.tsx:12-13 | High |
| FR-2.4 | The system shall display the portrait poster image supplied by `title.poster_portrait_url` as the visual lead for the title card. frontend/src/components/catalog/TitleCard.tsx:13 | High |
| FR-2.5 | The system shall display the title content type and release year, followed by the maturity rating and genre metadata, to help users evaluate a title before selecting it. frontend/src/components/catalog/TitleCard.tsx:16-18 | Medium |
| FR-2.6 | The system shall display no more than the first two genres for a title and shall separate displayed genres with ` / ` to preserve a compact card presentation. frontend/src/components/catalog/TitleCard.tsx:18 | Medium |

### Data Contract Examples

**Title Card Input:**

```json
{
  "title": {
    "title_id": "<title identifier>",
    "name": "<title name>",
    "poster_portrait_url": "<poster URL>",
    "content_type": "<content type>",
    "release_year": "<release year>",
    "maturity_rating": "<maturity rating>",
    "genres": ["<genre>", "<genre>"]
  }
}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | A title card presents at most two genres, even when the supplied title contains additional genre values. |
| BR-2.2 | The title identifier determines the title detail route destination. |

### Process Flow

1. **Receive Title Data**: The component receives a `title` value conforming to the `CatalogTitle` payload used by the card.
2. **Build the Card Presentation**: The component renders the title poster, content type, release year, title name, maturity rating, and up to two genres within the card.
3. **Expose Accessible Selection**: The component assigns an accessible label to the selectable link and alternative text to the poster image using the title name.
4. **Navigate on Selection**: When the user selects the card link, the application navigates to the route for the supplied title identifier.

## 11. Catalog Page Fetching

### Business Requirement

The system shall retrieve a page of public catalog titles from the catalog API so that consuming user experiences, including Community 0, can present available published content with configurable pagination. The capability shall use the configured API base URL, apply its documented pagination defaults when callers do not provide values, return the API result as a CatalogTitlePage payload, and expose unsuccessful API responses as actionable errors.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall request public catalog titles from the `/api/v1/catalog/titles` endpoint through the catalog request mechanism. Cite frontend/src/api/catalog.ts:16. | High |
| FR-2.2 | The system shall use a default page limit of 12 and a default offset of 0 when the caller does not supply pagination values. Cite frontend/src/api/catalog.ts:16. | High |
| FR-2.3 | The system shall include the supplied `limit` and `offset` values as query parameters when requesting a catalog-title page. Cite frontend/src/api/catalog.ts:16. | High |
| FR-2.4 | The system shall resolve a successful catalog-title request as a `CatalogTitlePage` payload for consuming frontend workflows. Cite frontend/src/api/catalog.ts:16. | High |
| FR-2.5 | The system shall reject unsuccessful catalog API responses with the API-provided `detail` message when available, or with `Catalog request failed.` when the response body cannot provide a detail message. Cite frontend/src/api/catalog.ts:16. | Medium |

### Data Contract Examples

**Catalog Title Page Request:**

```http
GET /api/v1/catalog/titles?limit=12&offset=0

Response: CatalogTitlePage
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Capacity | The catalog page request shall default to a page limit of 12 titles and an offset of 0 when pagination values are omitted. | frontend/src/api/catalog.ts:16 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | A catalog-title page defaults to 12 requested titles starting at offset 0. |
| BR-2.2 | Only successful API responses are parsed and returned as catalog page data; unsuccessful responses are exposed as errors. |

### Process Flow

1. **Resolve Pagination Inputs**: The capability accepts optional `limit` and `offset` inputs and substitutes 12 and 0 respectively when they are omitted.
2. **Build Catalog Request**: The capability constructs a catalog-title request using `/api/v1/catalog/titles` with `limit` and `offset` query parameters.
3. **Execute API Request**: The shared request operation sends the request using the configured API base URL and waits for the API response.
4. **Return or Reject Result**: A successful response is parsed as `CatalogTitlePage`; an unsuccessful response is rejected with its detail message or the catalog-request fallback message.

## 12. Catalog Page Rendering

### Business Requirement

The system shall present the public catalog home as an accessible, branded collection experience that communicates catalog availability while data is loading, when retrieval fails, when no titles are available, and when titles can be displayed. This ensures visitors receive an understandable outcome and a recovery action rather than an incomplete or ambiguous collection view.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall obtain titles, total, loading status, error information, and a retry action from the catalog hook before rendering the catalog page state. frontend/src/pages/CatalogPage.tsx:6 | Critical |
| FR-2.2 | The system shall render the public catalog hero with the page title, collection navigation link, and selected-title count, displaying an em dash instead of the total while catalog loading is active. frontend/src/pages/CatalogPage.tsx:10-18 | High |
| FR-2.3 | The system shall present a polite live loading section labelled "Loading catalog" and four non-interactive skeleton title cards while the catalog is loading. frontend/src/pages/CatalogPage.tsx:21-26 | High |
| FR-2.4 | The system shall present an alert containing the catalog retrieval error and provide a "Try again" control that invokes the retry action when an error is present. frontend/src/pages/CatalogPage.tsx:27-32 | Critical |
| FR-2.5 | The system shall present a polite empty-collection status message only when loading has completed, no error is present, and the title list is empty. frontend/src/pages/CatalogPage.tsx:33-35 | High |
| FR-2.6 | The system shall render the CatalogRail with the retrieved titles only when loading has completed, no error is present, and at least one title is available. frontend/src/pages/CatalogPage.tsx:36 | Critical |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | The selected-title total shall not be shown while loading is active; an em dash shall be shown instead. |
| BR-2.2 | The empty-collection message shall be shown only after loading completes successfully and returns no titles. |
| BR-2.3 | Catalog titles shall be passed to the catalog rail only after a successful, non-empty result is available. |

### Process Flow

1. **Initialize Catalog State**: The page obtains catalog titles, total count, loading status, error information, and the retry action from the catalog hook.
2. **Render Collection Header**: The page renders the branded hero, page heading, collection navigation link, and either the available total or a loading placeholder.
3. **Handle Loading**: When loading is active, the page announces catalog loading status and displays four skeleton cards.
4. **Handle Unavailable Catalog**: When an error is present, the page displays an alert with the error text and allows the visitor to retry retrieval.
5. **Display Result State**: After successful loading, the page displays an empty-collection message for zero titles or renders the available titles in the catalog rail.

## 13. Catalog API Response Handling

### Business Requirement

The system shall retrieve catalog resources from the configured API endpoint, return successfully parsed JSON to catalog consumers, and convert unsuccessful API responses into actionable errors so that users and dependent areas, including Community 0, receive consistent catalog-loading outcomes.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall combine the configured VITE_API_URL value, or an empty-string fallback when it is absent, with the requested API route before issuing the request. frontend/src/api/catalog.ts:3, frontend/src/api/catalog.ts:7 | High |
| FR-2.2 | The system shall issue a fetch request for the composed catalog URL and await its HTTP response before determining the result. frontend/src/api/catalog.ts:7 | Critical |
| FR-2.3 | The system shall treat every response for which response.ok is false as a failed catalog request and shall reject the operation rather than returning a success payload. frontend/src/api/catalog.ts:8-11 | Critical |
| FR-2.4 | The system shall parse a failed response as JSON when possible, use its detail value as the error message when present, and use "Catalog request failed." when parsing fails or detail is absent. frontend/src/api/catalog.ts:9-10 | High |
| FR-2.5 | The system shall parse and return the JSON body of a successful response as the caller's requested payload type. frontend/src/api/catalog.ts:12 | Critical |
| FR-2.6 | The system shall request catalog title pages using a default limit of 12 and default offset of 0 when callers do not provide pagination values. frontend/src/api/catalog.ts:16-17 | High |
| FR-2.7 | The system shall request an individual catalog title using the supplied title identifier at the /api/v1/catalog/titles/ endpoint. frontend/src/api/catalog.ts:21-22 | High |

### Data Contract Examples

**Catalog Failure Detail Payload:**

```json
{"detail":"Catalog request failed."}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | Only responses whose HTTP status is represented by response.ok may be returned as parsed catalog payloads. |
| BR-2.2 | Catalog page requests default to a limit of 12 titles and an offset of 0. |

### Process Flow

1. **Build Request URL**: The system obtains the configured API base URL, falls back to an empty base URL when it is unavailable, and appends the requested catalog route.
2. **Send and Await Request**: The system sends the composed URL through fetch and awaits the HTTP response.
3. **Handle API Failure**: When the response is unsuccessful, the system attempts to read a JSON detail message, applies the catalog failure fallback when necessary, and throws an Error.
4. **Return Catalog Payload**: When the response is successful, the system parses the response JSON and returns it to the catalog caller.

## 14. Catalog Page Rendering Verification

### Business Requirement

The system shall verify that the catalog page presents catalog retrieval outcomes as accessible, understandable user-facing states so that users can navigate available titles, understand temporary service failures, and distinguish an empty collection from a request that is still loading.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall render each successfully retrieved catalog title as a semantic link whose accessible name identifies the viewing action and title, and whose destination addresses that title, as verified by the expectation for "View Tide Country" and "/titles/title-1" in frontend/src/pages/CatalogPage.test.tsx:17. | High |
| FR-2.2 | The system shall expose a retrieved title's poster with alternative text that identifies the title, as verified by the "Tide Country poster" image lookup in frontend/src/pages/CatalogPage.test.tsx:18. | Medium |
| FR-2.3 | The system shall display an alert containing the failure detail when the catalog HTTP request returns an unsuccessful response, as verified for the 503 response detail "Offline" in frontend/src/pages/CatalogPage.test.tsx:22-24. | High |
| FR-2.4 | The system shall provide a user-operable "Try again" button after a catalog request failure so that the user can attempt retrieval again, as verified in frontend/src/pages/CatalogPage.test.tsx:25. | High |
| FR-2.5 | The system shall show the "Opening the archive" loading status while the catalog HTTP request remains unresolved, as verified using a pending fetch promise in frontend/src/pages/CatalogPage.test.tsx:29-31. | Medium |
| FR-2.6 | The system shall display "The collection is taking a breath." when a successful catalog response contains no items and shall not render title-view links in that state, as verified in frontend/src/pages/CatalogPage.test.tsx:35-37. | Medium |

### Data Contract Examples

**Catalog Success Response (Parsed JSON):**

```json
{
  "items": [
    {
      "title_id": "title-1",
      "content_type": "MOVIE",
      "name": "Tide Country",
      "synopsis": "A coastal story.",
      "release_year": 2024,
      "maturity_rating": "PG-13",
      "poster_portrait_url": "https://example.com/tide.jpg",
      "poster_landscape_url": "https://example.com/tide-landscape.jpg",
      "trailer_manifest_url": null,
      "genres": ["Drama"],
      "cast_members": ["Mara Iqbal"],
      "directors": ["Elena Price"]
    }
  ],
  "total": 1
}
```

**Catalog Error Response (Parsed JSON):**

```json
{
  "detail": "Offline"
}
```

**Empty Catalog Success Response (Parsed JSON):**

```json
{
  "items": [],
  "total": 0
}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | A successful response with an empty items collection is treated as an intentional empty collection state rather than as a retrieval failure. |
| BR-2.2 | A non-successful catalog response displays its returned detail as a recoverable error and makes a retry action available. |

### Process Flow

1. **Start catalog retrieval**: The catalog page initiates its HTTP retrieval and presents "Opening the archive" while the response remains pending.
2. **Render successful collection results**: When the response contains catalog items, the page presents each title as a semantic view link and exposes its poster with title-specific alternative text.
3. **Render empty collection outcome**: When the response succeeds with an empty items collection, the page displays the intentional empty-state message and omits title-view links.
4. **Recover from retrieval failure**: When the response is unsuccessful, the page presents the returned failure detail in an alert and offers a "Try again" action.

## 15. Individual Catalog Title Fetching

### Business Requirement

The system shall retrieve one published catalog title by its supplied title identifier so that catalog consumers can display and use the authoritative title details for a selected item. The capability shall use the configured API base URL and expose API failure details as actionable errors rather than treating unsuccessful responses as successful title data.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-2.1 | The system shall accept a title identifier as a string input when requesting an individual catalog title. frontend/src/api/catalog.ts:21 | High |
| FR-2.2 | The system shall request the individual published-title resource at /api/v1/catalog/titles/{titleId} for the supplied title identifier. frontend/src/api/catalog.ts:21 | Critical |
| FR-2.3 | The system shall return the successful individual-title response as a CatalogTitle promise for consuming frontend workflows. frontend/src/api/catalog.ts:21 | High |
| FR-2.4 | The system shall delegate the individual-title request to the shared request handler so that configured API URL resolution, JSON parsing, and API failure propagation are applied consistently. frontend/src/api/catalog.ts:21 | High |
| FR-2.5 | The system shall encode the supplied title identifier as a single URL path-segment value before constructing the individual-title request URL, so reserved URL characters cannot change the requested resource. frontend/src/api/catalog.ts:21 | High |

### Security Gaps & Considerations (Identified in Code)

- **Unencoded title identifier can alter the requested URL** (FR-2.5): The titleId value is interpolated directly into the request path without path-segment encoding. A value containing reserved characters such as '/', '?' or '#' can alter URL routing or query interpretation and cause a request for a resource other than the intended title. (`frontend/src/api/catalog.ts:21`)

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-2.1 | Only a single published catalog title is retrieved for each individual-title request. |

### Process Flow

1. **Receive title selection**: A frontend consumer supplies the selected title identifier to the individual catalog-title retrieval capability.
2. **Build and send catalog request**: The capability constructs the individual-title API path using the supplied identifier and delegates the request through the shared request handler. frontend/src/api/catalog.ts:21
3. **Process API response**: The shared request handler parses a successful JSON response and resolves the request as CatalogTitle data for the consumer.
4. **Expose request failure**: When the API response is unsuccessful, the shared request handler reads the available error detail and rejects the request with an error instead of returning title data.

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 0 | imports_from | frontend_src_hooks_usecatalog | frontend_src_pages_playbackpage | frontend/src/hooks/useCatalog.ts:1 |
| Community 0 | imports | frontend_src_hooks_usecatalog_usecatalog | frontend_src_pages_playbackpage | frontend/src/hooks/useCatalog.ts:15 |
| Community 0 | imports_from | frontend_src_pages_playbackpage | frontend_src_routes | frontend/src/routes.tsx:1 |
| Community 0 | imports_from | frontend_src_api_playback | frontend_src_types | frontend/src/types.ts:1 |
| Community 0 | imports_from | frontend_src_components_playback_heartbeatcontrols | frontend_src_types | frontend/src/types.ts:1 |
| Community 0 | imports_from | frontend_src_hooks_useplaybacksession | frontend_src_types | frontend/src/types.ts:1 |
| Community 0 | contains | frontend_src_types | frontend_src_types_playbacksession | frontend/src/types.ts:1 |
| Community 0 | imports_from | frontend_src_components_playback_playbackpanel | frontend_src_types | frontend/src/types.ts:1 |
| Community 0 | imports | frontend_src_components_playback_playbackpanel | frontend_src_types_catalogtitle | frontend/src/types.ts:3 |
| Community 0 | calls | frontend_src_hooks_usecatalog_usecatalog | frontend_src_pages_playbackpage_playbackpage | frontend/src/hooks/useCatalog.ts:15 |
| Community 0 | imports | frontend_src_pages_playbackpage_playbackpage | frontend_src_routes | frontend/src/routes.tsx:1 |
| Community 0 | references | frontend_src_components_playback_playbackpanel_playbackpanelprops | frontend_src_types_catalogtitle | frontend/src/types.ts:3 |
| Community 0 | contains | frontend_src_types | frontend_src_types_playbackinitializerequest | frontend/src/types.ts:1 |
| Community 0 | contains | frontend_src_types | frontend_src_types_deviceinfo | frontend/src/types.ts:1 |
| Community 0 | contains | frontend_src_types | frontend_src_types_playbackheartbeatrequest | frontend/src/types.ts:1 |
| Community 0 | contains | frontend_src_types | frontend_src_types_playbackheartbeatresponse | frontend/src/types.ts:1 |

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-2.1 | Classify Catalog Content | High | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| FR-2.2 | Represent Catalog Title Details | High | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| FR-2.3 | Return Paginated Catalog Results | High | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| FR-2.4 | Submit Playback Initialization Context | Critical | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| FR-2.5 | Describe Playback Device Capabilities | High | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| FR-2.6 | Establish Playback Session State | Critical | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| FR-2.7 | Report Playback Heartbeats | Critical | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| FR-2.8 | Apply Stream-Termination Decisions | Critical | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| BR-2.1 | A catalog title content type is restricted to `MOVIE` or `SERIES`. |  | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| BR-2.2 | A catalog title trailer manifest URL may be null. |  | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| BR-2.3 | A playback heartbeat response status is restricted to `ACK`. |  | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| FR-2.1 | Provide Stable Title Identity | Critical | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| FR-2.2 | Classify Content Type | High | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| FR-2.3 | Supply Core Catalog Metadata | High | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| FR-2.4 | Supply Portrait and Landscape Artwork | High | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| FR-2.5 | Represent Trailer Availability | Medium | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| FR-2.6 | Provide Discovery and Credit Metadata | Medium | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| BR-2.1 | A catalog title's content type must be either `MOVIE` or `SERIES`. |  | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| BR-2.2 | A catalog title may have no trailer manifest, represented by a `null` `trailer_manifest_url`. |  | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| FR-2.1 | Load Catalog Titles Using the Requested Limit | High | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| FR-2.2 | Expose Loaded Titles and Total Count | High | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| FR-2.3 | Represent Loading State Across Each Request | High | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| FR-2.4 | Clear Prior Errors Before Reloading | Medium | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| FR-2.5 | Report Catalog Load Failures | High | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| FR-2.6 | Support User-Initiated Retry | Medium | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| FR-2.7 | Prevent Updates After Consumer Cleanup | High | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| FR-2.8 | Provide the Catalog State Interface | High | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| BR-2.1 | A catalog load result shall be applied only while the consumer remains active. |  | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| BR-2.2 | A non-Error failure reason shall be represented by the fallback catalog-load error message. |  | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| FR-2.1 | Resolve Catalog API Base URL | High | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| FR-2.2 | Retrieve Paginated Catalog Titles | High | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| FR-2.3 | Return Typed Catalog Title Pages | High | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| FR-2.4 | Retrieve Published Catalog Title | High | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| FR-2.5 | Expose Catalog Request Failures | Critical | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| FR-2.6 | Use Shared Request Handling | Medium | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| BR-2.1 | Catalog title listing requests default to a limit of 12 titles and an offset of 0. |  | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| BR-2.2 | Only successful HTTP responses are parsed and returned as catalog data; unsuccessful responses are surfaced as errors. |  | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| BR-2.3 | Individual-title retrieval targets the published-title endpoint. |  | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| FR-2.1 | Render the catalog rail landmark | High | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |
| FR-2.2 | Provide an accessible collection heading | High | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |
| FR-2.3 | Present curated collection messaging | Medium | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |
| FR-2.4 | Render one title card per supplied title | Critical | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |
| FR-2.5 | Maintain stable title-card identity | High | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |
| BR-2.1 | The catalog rail shall use the fixed user-facing collection labels "CURATED FOR THE NIGHT" and "Now showing". |  | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |
| BR-2.2 | Each rendered title card shall be identified by the supplied CatalogTitle title_id. |  | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |
| FR-2.1 | Retrieve Catalog View State | Critical | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| FR-2.2 | Present Catalog Identity and Title Count | High | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| FR-2.3 | Provide Accessible Catalog Navigation | High | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| FR-2.4 | Display Loading Placeholder State | High | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| FR-2.5 | Display Failure State and Retry Action | Critical | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| FR-2.6 | Handle Empty and Populated Catalogs | High | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| BR-2.1 | The selected-title count shall remain unavailable while catalog loading is active. |  | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| BR-2.2 | The empty-collection state and populated catalog rail shall be shown only after loading completes and only when no catalog error is present. |  | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| FR-2.1 | Request Catalog Titles by Page Limit | High | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| FR-2.2 | Expose Loading State During Retrieval | High | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| FR-2.3 | Publish Retrieved Catalog Page | High | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| FR-2.4 | Represent Retrieval Failures | High | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| FR-2.5 | Retry Catalog Retrieval on Demand | Medium | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| FR-2.6 | Prevent Updates After Consumer Disposal | High | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| BR-2.1 | A successful catalog retrieval replaces the currently exposed titles and total with the latest returned page values. |  | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| BR-2.2 | A retry initiates a new retrieval attempt without requiring the consumer to change the requested limit. |  | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| BR-2.3 | State from a completed request shall be discarded when the consumer is no longer active. |  | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| FR-2.1 | Register Catalog Root Route | Critical | [8. Catalog Route Registration](#8-catalog-route-registration) |
| FR-2.2 | Register Title Playback Route | Critical | [8. Catalog Route Registration](#8-catalog-route-registration) |
| FR-2.3 | Preserve Title Identifier Placeholder | High | [8. Catalog Route Registration](#8-catalog-route-registration) |
| FR-2.4 | Bind Catalog Route to Catalog Page | High | [8. Catalog Route Registration](#8-catalog-route-registration) |
| FR-2.5 | Bind Playback Route to Playback Page | High | [8. Catalog Route Registration](#8-catalog-route-registration) |
| BR-2.1 | The catalog is available at the root URL '/'. |  | [8. Catalog Route Registration](#8-catalog-route-registration) |
| BR-2.2 | Playback URLs shall follow the '/titles/:titleId' pattern. |  | [8. Catalog Route Registration](#8-catalog-route-registration) |
| FR-2.1 | Provide a browser router | Critical | [9. Application Router Hosting](#9-application-router-hosting) |
| FR-2.2 | Resolve configured routes | Critical | [9. Application Router Hosting](#9-application-router-hosting) |
| FR-2.3 | Render persistent catalog header | High | [9. Application Router Hosting](#9-application-router-hosting) |
| FR-2.4 | Provide catalog-home navigation | High | [9. Application Router Hosting](#9-application-router-hosting) |
| FR-2.5 | Render persistent site footer | Medium | [9. Application Router Hosting](#9-application-router-hosting) |
| BR-2.1 | The application shall provide one browser-router boundary for the routed application. |  | [9. Application Router Hosting](#9-application-router-hosting) |
| BR-2.2 | The catalog-home wordmark shall target the root path. |  | [9. Application Router Hosting](#9-application-router-hosting) |
| FR-2.1 | Render a Selectable Title Card | High | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| FR-2.2 | Navigate to the Selected Title | Critical | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| FR-2.3 | Provide Accessible Title Identification | High | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| FR-2.4 | Display Poster Artwork | High | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| FR-2.5 | Display Core Catalog Metadata | Medium | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| FR-2.6 | Limit Displayed Genres | Medium | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| BR-2.1 | A title card presents at most two genres, even when the supplied title contains additional genre values. |  | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| BR-2.2 | The title identifier determines the title detail route destination. |  | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| FR-2.1 | Retrieve Catalog Title Pages | High | [11. Catalog Page Fetching](#11-catalog-page-fetching) |
| FR-2.2 | Apply Default Pagination | High | [11. Catalog Page Fetching](#11-catalog-page-fetching) |
| FR-2.3 | Transmit Caller Pagination | High | [11. Catalog Page Fetching](#11-catalog-page-fetching) |
| FR-2.4 | Return Typed Catalog Page Results | High | [11. Catalog Page Fetching](#11-catalog-page-fetching) |
| FR-2.5 | Surface Catalog API Failures | Medium | [11. Catalog Page Fetching](#11-catalog-page-fetching) |
| BR-2.1 | A catalog-title page defaults to 12 requested titles starting at offset 0. |  | [11. Catalog Page Fetching](#11-catalog-page-fetching) |
| BR-2.2 | Only successful API responses are parsed and returned as catalog page data; unsuccessful responses are exposed as errors. |  | [11. Catalog Page Fetching](#11-catalog-page-fetching) |
| FR-2.1 | Retrieve Catalog View State | Critical | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| FR-2.2 | Render Catalog Hero and Title Count | High | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| FR-2.3 | Present Loading Feedback | High | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| FR-2.4 | Present Retrieval Failure and Retry | Critical | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| FR-2.5 | Present Empty Collection State | High | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| FR-2.6 | Render Available Catalog Titles | Critical | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| BR-2.1 | The selected-title total shall not be shown while loading is active; an em dash shall be shown instead. |  | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| BR-2.2 | The empty-collection message shall be shown only after loading completes successfully and returns no titles. |  | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| BR-2.3 | Catalog titles shall be passed to the catalog rail only after a successful, non-empty result is available. |  | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| FR-2.1 | Compose Catalog API Requests | High | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| FR-2.2 | Issue Catalog Fetch Requests | Critical | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| FR-2.3 | Reject Unsuccessful API Responses | Critical | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| FR-2.4 | Expose API Failure Detail | High | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| FR-2.5 | Return Parsed Success Payloads | Critical | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| FR-2.6 | Retrieve Default Catalog Pages | High | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| FR-2.7 | Retrieve Published Catalog Titles | High | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| BR-2.1 | Only responses whose HTTP status is represented by response.ok may be returned as parsed catalog payloads. |  | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| BR-2.2 | Catalog page requests default to a limit of 12 titles and an offset of 0. |  | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| FR-2.1 | Render retrieved titles as navigable links | High | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| FR-2.2 | Display title poster alternative text | Medium | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| FR-2.3 | Present recoverable catalog request failures | High | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| FR-2.4 | Offer retry after catalog failure | High | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| FR-2.5 | Show loading status while retrieval is pending | Medium | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| FR-2.6 | Present an intentional empty collection state | Medium | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| BR-2.1 | A successful response with an empty items collection is treated as an intentional empty collection state rather than as a retrieval failure. |  | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| BR-2.2 | A non-successful catalog response displays its returned detail as a recoverable error and makes a retry action available. |  | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| FR-2.1 | Accept a catalog title identifier | High | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) |
| FR-2.2 | Request the individual-title endpoint | Critical | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) |
| FR-2.3 | Return typed title data | High | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) |
| FR-2.4 | Use shared API request handling | High | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) |
| FR-2.5 | Preserve identifier boundaries in the request URL | High | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) |
| BR-2.1 | Only a single published catalog title is retrieved for each individual-title request. |  | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| frontend_src_types | frontend/src/types.ts | 1 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| frontend_src_types_catalogtitle | frontend/src/types.ts | 3 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| frontend_src_hooks_usecatalog | frontend/src/hooks/useCatalog.ts | 1 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| frontend_src_api_catalog | frontend/src/api/catalog.ts | 1 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| frontend_src_components_catalog_catalograil | frontend/src/components/catalog/CatalogRail.tsx | 1 | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |
| frontend_src_pages_catalogpage | frontend/src/pages/CatalogPage.tsx | 1 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| frontend_src_hooks_usecatalog_usecatalog | frontend/src/hooks/useCatalog.ts | 15 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| frontend_src_routes | frontend/src/routes.tsx | 1 | [8. Catalog Route Registration](#8-catalog-route-registration) |
| frontend_src_app | frontend/src/App.tsx | 1 | [9. Application Router Hosting](#9-application-router-hosting) |
| frontend_src_components_catalog_titlecard | frontend/src/components/catalog/TitleCard.tsx | 1 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| frontend_src_api_catalog_fetchcatalogtitles | frontend/src/api/catalog.ts | 16 | [11. Catalog Page Fetching](#11-catalog-page-fetching) |
| frontend_src_pages_catalogpage_catalogpage | frontend/src/pages/CatalogPage.tsx | 5 | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| frontend_src_api_catalog_request | frontend/src/api/catalog.ts | 6 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| frontend_src_pages_catalogpage_test | frontend/src/pages/CatalogPage.test.tsx | 1 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| frontend_src_api_catalog_fetchcatalogtitle | frontend/src/api/catalog.ts | 21 | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) |
