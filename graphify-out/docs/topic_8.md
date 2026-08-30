# Community 8

## Contents

- [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification)
- [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination)
- [3. Pagination Bound Validation](#3-pagination-bound-validation)
- [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling)
- [5. Database-Independent Health Availability](#5-database-independent-health-availability)
- [Slice relationships](#slice-relationships)
- [Area flow](#area-flow)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

This area owns verification of the public catalog HTTP contract. It establishes expected health behavior without database dependence, publication-aware title listing with pagination, validation of pagination bounds, and missing-title responses. The tests define observable client-facing behavior for these catalog endpoints.

### Slice relationships

```mermaid
flowchart TD
  backend_tests_test_catalog_api["test_catalog_api.py"] -->|contains| backend_tests_test_catalog_api_test_catalog_lists_only_published_titles_with_pagination["test_catalog_lists_only_published_titles_with_pagination#40;#41;"]
  backend_tests_test_catalog_api["test_catalog_api.py"] -->|contains| backend_tests_test_catalog_api_test_catalog_rejects_invalid_pagination_bounds["test_catalog_rejects_invalid_pagination_bounds#40;#41;"]
  backend_tests_test_catalog_api["test_catalog_api.py"] -->|contains| backend_tests_test_catalog_api_test_catalog_returns_404_for_missing_title["test_catalog_returns_404_for_missing_title#40;#41;"]
  backend_tests_test_catalog_api["test_catalog_api.py"] -->|contains| backend_tests_test_catalog_api_test_health_is_database_independent["test_health_is_database_independent#40;#41;"]
  backend_tests_test_catalog_api["test_catalog_api.py"] -->|rationale_for| backend_tests_test_catalog_api_rationale_1["backend_tests_test_catalog_api_rationale_1"]
  backend_tests_test_catalog_api_test_health_is_database_independent["test_health_is_database_independent#40;#41;"] -->|rationale_for| backend_tests_test_catalog_api_rationale_7["backend_tests_test_catalog_api_rationale_7"]
  backend_tests_test_catalog_api_test_health_is_database_independent["test_health_is_database_independent#40;#41;"] -->|references| backend_tests_test_catalog_api_py_asyncclient["backend_tests_test_catalog_api_py_asyncclient"]
  backend_tests_test_catalog_api_py_asyncclient["backend_tests_test_catalog_api_py_asyncclient"] -->|references| backend_tests_test_catalog_api_test_catalog_lists_only_published_titles_with_pagination["test_catalog_lists_only_published_titles_with_pagination#40;#41;"]
  backend_tests_test_catalog_api_py_asyncclient["backend_tests_test_catalog_api_py_asyncclient"] -->|references| backend_tests_test_catalog_api_test_catalog_rejects_invalid_pagination_bounds["test_catalog_rejects_invalid_pagination_bounds#40;#41;"]
  backend_tests_test_catalog_api_py_asyncclient["backend_tests_test_catalog_api_py_asyncclient"] -->|references| backend_tests_test_catalog_api_test_catalog_returns_404_for_missing_title["test_catalog_returns_404_for_missing_title#40;#41;"]
  backend_tests_test_catalog_api_test_catalog_lists_only_published_titles_with_pagination["test_catalog_lists_only_published_titles_with_pagination#40;#41;"] -->|rationale_for| backend_tests_test_catalog_api_rationale_14["backend_tests_test_catalog_api_rationale_14"]
  backend_tests_test_catalog_api_test_catalog_rejects_invalid_pagination_bounds["test_catalog_rejects_invalid_pagination_bounds#40;#41;"] -->|rationale_for| backend_tests_test_catalog_api_rationale_24["backend_tests_test_catalog_api_rationale_24"]
  backend_tests_test_catalog_api_test_catalog_returns_404_for_missing_title["test_catalog_returns_404_for_missing_title#40;#41;"] -->|rationale_for| backend_tests_test_catalog_api_rationale_31["backend_tests_test_catalog_api_rationale_31"]
```

### Area flow

```mermaid
flowchart TD
  backend_tests_test_catalog_api --> backend_tests_test_catalog_api_test_health_is_database_independent
  backend_tests_test_catalog_api --> backend_tests_test_catalog_api_test_catalog_lists_only_published_titles_with_pagination
  backend_tests_test_catalog_api --> backend_tests_test_catalog_api_test_catalog_rejects_invalid_pagination_bounds
  backend_tests_test_catalog_api --> backend_tests_test_catalog_api_test_catalog_returns_404_for_missing_title
```

## 1. Public Catalog API Contract Verification

### Business Requirement

The system shall provide a stable public catalog HTTP contract that keeps liveness checks available independently of catalog queries, exposes published titles through a paginated response, rejects invalid pagination inputs, and returns an explicit not-found result for unavailable titles. This contract enables clients to reliably determine service availability, browse visible catalog content, validate request parameters, and distinguish absent resources from successful responses.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-8.1 | The system shall return HTTP 200 for GET /api/health without requiring a catalog query and shall return the JSON response {"status":"ok"}. backend/tests/test_catalog_api.py:8-10 | Critical |
| FR-8.2 | The system shall return catalog titles through GET /api/v1/catalog/titles using the documented paginated response wrapper and shall apply the published-title visibility rule. backend/tests/test_catalog_api.py:14-19 | High |
| FR-8.3 | The system shall return HTTP 200 for a valid catalog page request and shall include a total value and an items collection whose requested page size is reflected in the returned item count. backend/tests/test_catalog_api.py:15-19 | High |
| FR-8.4 | The system shall reject catalog requests with limit values of 0 or 51 and offset values below 0 by returning HTTP 422. backend/tests/test_catalog_api.py:24-26 | High |
| FR-8.5 | The system shall return HTTP 404 for a title identifier that does not resolve to an available title and shall provide the detail message "Title not found.". backend/tests/test_catalog_api.py:31-33 | High |

### Data Contract Examples

**Health Check Success Response:**

```json
{"status":"ok"}
```

**Catalog Title Page Success Response:**

```json
{"total":2,"items":[{"name":"Brass Sky"}]}
```

**Missing Title Error Response:**

```json
{"detail":"Title not found."}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Input Validation | Catalog pagination shall fail closed with HTTP 422 when limit is below 1, exceeds 50, or offset is negative. | backend/tests/test_catalog_api.py:24-26 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-8.1 | Health status remains available without a catalog query. backend/tests/test_catalog_api.py:6-10 |
| BR-8.2 | Catalog listing exposes only published titles. backend/tests/test_catalog_api.py:13-19 |
| BR-8.3 | Catalog limit values must be within 1 through 50, and offset values must be zero or greater. backend/tests/test_catalog_api.py:24-26 |

### Process Flow

1. **Check Service Liveness**: A client sends GET /api/health, and the system returns HTTP 200 with a status of ok without performing a catalog query.
2. **Validate Catalog Pagination**: A client sends GET /api/v1/catalog/titles with limit and offset values, and the system rejects out-of-range limits or negative offsets with HTTP 422.
3. **Return a Catalog Page**: For valid pagination values, the system applies the published-title visibility rule and returns HTTP 200 with total and items fields.
4. **Handle an Unavailable Title**: A client requests an individual title by identifier, and the system returns HTTP 404 with the detail message Title not found. when no title is available.

## 2. Published Catalog Title Listing with Pagination

### Business Requirement

The system shall provide a public catalog endpoint that returns only published titles in a documented paginated response wrapper, so catalog consumers can browse visible titles predictably without receiving unavailable records. The listing contract shall report the total number of visible titles and return the requested page of title items, as verified by backend/tests/test_catalog_api.py:14-19.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-8.1 | The system shall accept GET requests for the public catalog title listing at /api/v1/catalog/titles, including pagination query parameters, as exercised by backend/tests/test_catalog_api.py:15. | Critical |
| FR-8.2 | The system shall return HTTP 200 for a valid paginated catalog title-list request, as asserted by backend/tests/test_catalog_api.py:16. | Critical |
| FR-8.3 | The system shall list only published titles in public catalog responses and shall apply that visibility rule before producing the requested page, as documented and verified by backend/tests/test_catalog_api.py:14-19. | Critical |
| FR-8.4 | The system shall return a parsed JSON response containing total and items fields for a valid title-list request, as asserted by backend/tests/test_catalog_api.py:17-18. | High |
| FR-8.5 | The system shall apply the supplied limit and offset so that a request with limit=1 and offset=1 returns exactly one item from the corresponding page, as asserted by backend/tests/test_catalog_api.py:15 and backend/tests/test_catalog_api.py:18. | High |
| FR-8.6 | The system shall include a name field for each returned title item, and the item selected by the tested page shall have the name Brass Sky, as asserted by backend/tests/test_catalog_api.py:19. | High |
| FR-8.7 | The system shall reject limit values of 0 and 51 and offset values below 0 with HTTP 422 rather than processing an invalid page request, as asserted by backend/tests/test_catalog_api.py:23-25. | High |

### Data Contract Examples

**Paginated Published Title List Response:**

```json
{
  "total": 2,
  "items": [
    {
      "name": "Brass Sky"
    }
  ]
}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Input Validation | The pagination interface shall fail closed with HTTP 422 for limit values of 0 and 51 and for an offset of -1. | backend/tests/test_catalog_api.py:23-25 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-8.1 | Public catalog listing responses include only published titles. |
| BR-8.2 | A valid list response reports the total visible-title count independently of the number of items returned for the requested page. |

### Process Flow

1. **Receive catalog page request**: The system receives a GET request for /api/v1/catalog/titles with optional limit and offset query parameters.
2. **Validate pagination parameters**: The system validates the requested pagination bounds and returns HTTP 422 when the limit or offset is outside the accepted range.
3. **Select visible titles**: The system applies the published-title visibility rule and determines the total number of titles eligible for the public catalog.
4. **Apply requested page**: The system applies the requested offset and limit to the visible title set before constructing the response items.
5. **Return paginated response**: The system returns HTTP 200 with a JSON wrapper containing total and items, including each returned title's name.

## 3. Pagination Bound Validation

### Business Requirement

The system shall validate pagination query parameters for the public catalog title-listing endpoint and reject values outside documented bounds with an HTTP 422 response, preventing invalid page requests from being processed and ensuring clients receive consistent input-validation behavior.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-8.1 | The system shall validate pagination bounds on requests to `/api/v1/catalog/titles` before accepting the request, as exercised by `test_catalog_rejects_invalid_pagination_bounds()` in backend/tests/test_catalog_api.py:23. | High |
| FR-8.2 | The system shall reject a catalog title-listing request whose `limit` query parameter is `0` with HTTP 422, as asserted in backend/tests/test_catalog_api.py:25. | High |
| FR-8.3 | The system shall reject a catalog title-listing request whose `limit` query parameter is `51` with HTTP 422, enforcing the tested upper pagination bound, as asserted in backend/tests/test_catalog_api.py:26. | High |
| FR-8.4 | The system shall reject a catalog title-listing request whose `offset` query parameter is `-1` with HTTP 422, as asserted in backend/tests/test_catalog_api.py:27. | High |

### Data Contract Examples

**Catalog Title Listing Response (Observed Example):**

```json
{"total": 2, "items": [{"name": "Brass Sky"}]}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Input Validation | The catalog title-listing endpoint shall fail closed with HTTP 422 for the tested invalid pagination values: `limit=0`, `limit=51`, and `offset=-1`. | backend/tests/test_catalog_api.py:25-27 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-8.1 | A pagination limit of zero is invalid. |
| BR-8.2 | A pagination limit of fifty-one is invalid. |
| BR-8.3 | A negative pagination offset is invalid. |

### Process Flow

1. **Receive catalog listing request**: The system receives a GET request for `/api/v1/catalog/titles` with optional `limit` and `offset` query parameters.
2. **Validate pagination bounds**: The system evaluates supplied pagination values against the accepted bounds before processing the title-listing request.
3. **Reject invalid values**: When `limit` is zero, `limit` is fifty-one, or `offset` is negative, the system terminates request processing and returns HTTP 422.
4. **Proceed only with valid pagination**: The system permits catalog listing processing only after pagination validation does not identify an invalid bound.

## 4. Missing Catalog Title Response Handling

### Business Requirement

The system shall provide an explicit not-found response when a client requests a catalog title that is unavailable, so clients can distinguish a missing title from a successful catalog response and handle the condition predictably.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-8.1 | The system shall accept a GET request for an individually addressed catalog title, including the unavailable title request exercised at `/api/v1/catalog/titles/00000000-0000-0000-0000-000000000000`. Cite backend/tests/test_catalog_api.py:32. | High |
| FR-8.2 | The system shall return HTTP status 404 when the requested catalog title is unavailable. Cite backend/tests/test_catalog_api.py:33. | Critical |
| FR-8.3 | The system shall include a JSON `detail` value of `Title not found.` in the response for an unavailable catalog title. Cite backend/tests/test_catalog_api.py:34. | High |
| FR-8.4 | The system shall return the missing-title explanation as a parsed JSON response field rather than requiring clients to interpret an unstructured response body. Cite backend/tests/test_catalog_api.py:34. | Medium |

### Data Contract Examples

**Missing Catalog Title Response:**

```json
{"detail":"Title not found."}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-8.1 | An unavailable catalog title shall be represented by HTTP 404 and the explicit detail message `Title not found.`. |

### Process Flow

1. **Receive Title Request**: A client requests an individually addressed catalog title through the catalog titles endpoint.
2. **Determine Title Availability**: The system evaluates whether the requested catalog title is available.
3. **Return Not-Found Result**: When the title is unavailable, the system returns HTTP 404.
4. **Provide Error Detail**: The system returns a JSON response whose `detail` field states `Title not found.`.

## 5. Database-Independent Health Availability

### Business Requirement

The system shall provide a database-independent health endpoint so that liveness remains available even when catalog data cannot be queried, enabling infrastructure and operational checks to distinguish basic service availability from catalog access failures.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-8.1 | The system shall accept an HTTP GET request at `/api/health` for liveness verification. Cite backend/tests/test_catalog_api.py:8. | Critical |
| FR-8.2 | The system shall return HTTP status code 200 when the health endpoint is evaluated. Cite backend/tests/test_catalog_api.py:9. | Critical |
| FR-8.3 | The system shall return the JSON response body `{"status": "ok"}` from `/api/health` when liveness is available. Cite backend/tests/test_catalog_api.py:10. | High |
| FR-8.4 | The system shall keep liveness available without performing a catalog query, so that health availability does not depend on catalog database access. Cite backend/tests/test_catalog_api.py:7. | Critical |

### Data Contract Examples

**Health Success Response:**

```json
{"status":"ok"}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-8.1 | Liveness verification is independent of catalog-query availability. |
| BR-8.2 | A successful health result uses HTTP 200 and the exact status value `ok`. |

### Process Flow

1. **Receive Liveness Request**: A client sends an HTTP GET request to `/api/health`.
2. **Evaluate Service Liveness Independently**: The system evaluates liveness without requiring a catalog query.
3. **Return Health Result**: The system returns HTTP 200 with the JSON payload `{"status":"ok"}` when liveness is available.

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-8.1 | Database-Independent Health Check | Critical | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| FR-8.2 | Published Title Pagination | High | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| FR-8.3 | Catalog Page Response Shape | High | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| FR-8.4 | Pagination Bound Enforcement | High | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| FR-8.5 | Missing Title Response | High | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| BR-8.1 | Health status remains available without a catalog query. backend/tests/test_catalog_api.py:6-10 |  | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| BR-8.2 | Catalog listing exposes only published titles. backend/tests/test_catalog_api.py:13-19 |  | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| BR-8.3 | Catalog limit values must be within 1 through 50, and offset values must be zero or greater. backend/tests/test_catalog_api.py:24-26 |  | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| FR-8.1 | Provide the public title-list endpoint | Critical | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| FR-8.2 | Return successful list responses | Critical | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| FR-8.3 | Apply published-title visibility | Critical | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| FR-8.4 | Return the documented pagination wrapper | High | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| FR-8.5 | Honor limit and offset pagination | High | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| FR-8.6 | Expose title names in list items | High | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| FR-8.7 | Reject invalid pagination bounds | High | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| BR-8.1 | Public catalog listing responses include only published titles. |  | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| BR-8.2 | A valid list response reports the total visible-title count independently of the number of items returned for the requested page. |  | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| FR-8.1 | Validate pagination requests | High | [3. Pagination Bound Validation](#3-pagination-bound-validation) |
| FR-8.2 | Reject zero limit | High | [3. Pagination Bound Validation](#3-pagination-bound-validation) |
| FR-8.3 | Reject excessive limit | High | [3. Pagination Bound Validation](#3-pagination-bound-validation) |
| FR-8.4 | Reject negative offset | High | [3. Pagination Bound Validation](#3-pagination-bound-validation) |
| BR-8.1 | A pagination limit of zero is invalid. |  | [3. Pagination Bound Validation](#3-pagination-bound-validation) |
| BR-8.2 | A pagination limit of fifty-one is invalid. |  | [3. Pagination Bound Validation](#3-pagination-bound-validation) |
| BR-8.3 | A negative pagination offset is invalid. |  | [3. Pagination Bound Validation](#3-pagination-bound-validation) |
| FR-8.1 | Accept Missing Title Lookup Requests | High | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) |
| FR-8.2 | Return Not-Found Status | Critical | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) |
| FR-8.3 | Return Explicit Missing-Title Detail | High | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) |
| FR-8.4 | Preserve Structured Error Response | Medium | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) |
| BR-8.1 | An unavailable catalog title shall be represented by HTTP 404 and the explicit detail message `Title not found.`. |  | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) |
| FR-8.1 | Expose Health Endpoint | Critical | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |
| FR-8.2 | Return Successful Liveness Status | Critical | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |
| FR-8.3 | Return Stable Health Payload | High | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |
| FR-8.4 | Avoid Catalog Query Dependency | Critical | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |
| BR-8.1 | Liveness verification is independent of catalog-query availability. |  | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |
| BR-8.2 | A successful health result uses HTTP 200 and the exact status value `ok`. |  | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| backend_tests_test_catalog_api | backend/tests/test_catalog_api.py | 1 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| backend_tests_test_catalog_api_test_catalog_lists_only_published_titles_with_pagination | backend/tests/test_catalog_api.py | 13 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| backend_tests_test_catalog_api_test_catalog_rejects_invalid_pagination_bounds | backend/tests/test_catalog_api.py | 23 | [3. Pagination Bound Validation](#3-pagination-bound-validation) |
| backend_tests_test_catalog_api_test_catalog_returns_404_for_missing_title | backend/tests/test_catalog_api.py | 30 | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) |
| backend_tests_test_catalog_api_test_health_is_database_independent | backend/tests/test_catalog_api.py | 6 | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |
