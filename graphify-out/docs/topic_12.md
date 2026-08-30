# Community 12

## Contents

- [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval)
- [Related topics](#related-topics)
- [Slice relationships](#slice-relationships)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

This area owns retrieval of catalog title pages through the catalog service. It shall provide title results using caller-supplied pagination inputs and return the CatalogTitlePage contract for downstream consumers.

### Slice relationships

```mermaid
flowchart TD
  backend_app_services_catalog_service_catalogservice_list_titles[".list_titles#40;#41;"] -->|references| backend_app_services_catalog_service_py_catalogtitlepage["backend_app_services_catalog_service_py_catalogtitlepage"]
  backend_app_services_catalog_service_catalogservice_list_titles[".list_titles#40;#41;"] -->|rationale_for| backend_app_services_catalog_service_rationale_19["backend_app_services_catalog_service_rationale_19"]
```

## 1. Paginated Catalog Title Retrieval

### Business Requirement

The system shall provide a bounded, paginated retrieval capability for published catalog titles so that catalog discovery consumers receive only public metadata, can request a defined result window, and can determine the total number of published titles available.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-12.1 | The system shall accept a maximum result count and a record-skip offset when retrieving catalog titles through the asynchronous list_titles method. backend/app/services/catalog_service.py:18 | High |
| FR-12.2 | The system shall delegate title retrieval to the repository's list_published operation using the supplied limit and offset so that the returned title set is restricted to published catalog records. backend/app/services/catalog_service.py:25 | Critical |
| FR-12.3 | The system shall return the total count supplied by the published-title repository query in the CatalogTitlePage response, independent of the number of items in the requested page. backend/app/services/catalog_service.py:25-28 | High |
| FR-12.4 | The system shall validate every repository title record as a CatalogTitle model before including it in the paginated response. backend/app/services/catalog_service.py:27 | High |
| FR-12.5 | The system shall package the validated title items and total count into a CatalogTitlePage result for the caller. backend/app/services/catalog_service.py:26-28 | High |

### Data Contract Examples

**Published Catalog Title Page:**

```json
{
  "items": [],
  "total": 0
}
```

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Performance | The system shall bound each retrieval result set by the caller-provided limit parameter, which represents the maximum result count for the page. | backend/app/services/catalog_service.py:18 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-12.1 | Only titles returned by the published-title repository operation are eligible for inclusion in the catalog title page. |
| BR-12.2 | The total in the page represents the repository-reported count of published titles rather than the count of items in the current page. |

### Process Flow

1. **Receive Pagination Window**: The capability receives the requested maximum result count and the number of records to skip.
2. **Retrieve Published Records**: The capability asynchronously requests published titles and their total count from the catalog repository using the supplied pagination values.
3. **Validate Title Records**: The capability converts each returned repository record into a validated CatalogTitle model.
4. **Construct Page Response**: The capability returns a CatalogTitlePage containing the validated items and the repository-reported total.

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 0 | method | backend_app_services_catalog_service_catalogservice | backend_app_services_catalog_service_catalogservice_list_titles | backend/app/services/catalog_service.py:18 |

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-12.1 | Accept Pagination Parameters | High | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |
| FR-12.2 | Retrieve Published Titles Only | Critical | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |
| FR-12.3 | Preserve Repository Total | High | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |
| FR-12.4 | Validate Returned Title Metadata | High | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |
| FR-12.5 | Return a Paginated Title Page | High | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |
| BR-12.1 | Only titles returned by the published-title repository operation are eligible for inclusion in the catalog title page. |  | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |
| BR-12.2 | The total in the page represents the repository-reported count of published titles rather than the count of items in the current page. |  | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| backend_app_services_catalog_service_catalogservice_list_titles | backend/app/services/catalog_service.py | 18 | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |
