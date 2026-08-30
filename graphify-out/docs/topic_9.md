# Community 9

## Contents

- [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition)
- [2. Catalog Title Response Representation](#2-catalog-title-response-representation)
- [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response)
- [4. Public Schema Package Exports](#4-public-schema-package-exports)
- [Related topics](#related-topics)
- [Slice relationships](#slice-relationships)
- [Area flow](#area-flow)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

This area owns the public response schemas for catalog titles and paginated catalog-title results. It provides a stable schema package surface for catalog consumers, including the router and service functionality documented in Community 0 and the catalog model functionality documented in Community 1. The area also exposes these response types through the schemas package.

### Slice relationships

```mermaid
flowchart TD
  backend_app_schemas_init["schemas/__init__.py"] -->|re_exports| backend_app_schemas_catalog["schemas/catalog.py"]
  backend_app_schemas_init["schemas/__init__.py"] -->|imports| backend_app_schemas_catalog_catalogtitle["CatalogTitle"]
  backend_app_schemas_init["schemas/__init__.py"] -->|imports| backend_app_schemas_catalog_catalogtitlepage["CatalogTitlePage"]
  backend_app_schemas_init["schemas/__init__.py"] -->|rationale_for| backend_app_schemas_init_rationale_1["backend_app_schemas_init_rationale_1"]
  backend_app_schemas_catalog["schemas/catalog.py"] -->|contains| backend_app_schemas_catalog_catalogtitle["CatalogTitle"]
  backend_app_schemas_catalog["schemas/catalog.py"] -->|contains| backend_app_schemas_catalog_catalogtitlepage["CatalogTitlePage"]
  backend_app_schemas_catalog["schemas/catalog.py"] -->|rationale_for| backend_app_schemas_catalog_rationale_1["backend_app_schemas_catalog_rationale_1"]
  backend_app_schemas_catalog_catalogtitle["CatalogTitle"] -->|rationale_for| backend_app_schemas_catalog_rationale_11["backend_app_schemas_catalog_rationale_11"]
  backend_app_schemas_catalog_catalogtitlepage["CatalogTitlePage"] -->|rationale_for| backend_app_schemas_catalog_rationale_30["backend_app_schemas_catalog_rationale_30"]
```

### Area flow

```mermaid
flowchart TD
  backend_app_schemas_init --> backend_app_schemas_catalog
  backend_app_schemas_catalog --> backend_app_schemas_catalog_catalogtitle
  backend_app_schemas_catalog --> backend_app_schemas_catalog_catalogtitlepage
  backend_app_schemas_init --> backend_app_schemas_catalog_catalogtitle
  backend_app_schemas_init --> backend_app_schemas_catalog_catalogtitlepage
```

## 1. Public Catalog Response Schema Definition

### Business Requirement

The system shall define a stable public response contract for catalog discovery so that catalog consumers receive complete, consistently typed title metadata and paginated result sets. The contract shall support the catalog routing and service capabilities in Community 0 while representing catalog content classifications supplied by Community 1.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-9.1 | The system shall expose each public catalog title with a UUID title identifier and a ContentType classification through the title_id and content_type fields. backend/app/schemas/catalog.py:13-14 | Critical |
| FR-9.2 | The system shall expose a catalog title's name, synopsis, release year, maturity rating, portrait poster URL, and landscape poster URL in the public title response. backend/app/schemas/catalog.py:15-20 | High |
| FR-9.3 | The system shall allow trailer_manifest_url to be absent by representing it as a nullable string, so titles without a trailer manifest remain valid public responses. backend/app/schemas/catalog.py:21 | High |
| FR-9.4 | The system shall expose genres, cast_members, and directors as lists of strings for every public catalog title response. backend/app/schemas/catalog.py:22-24 | High |
| FR-9.5 | The system shall permit CatalogTitle responses to be populated from source object attributes by enabling Pydantic from_attributes configuration. backend/app/schemas/catalog.py:26 | High |
| FR-9.6 | The system shall represent a paginated catalog discovery response as an items list of CatalogTitle records and a total result count. backend/app/schemas/catalog.py:32-33 | Critical |

### Data Contract Examples

**Catalog Title Response:**

```json
{
  "title_id": "00000000-0000-0000-0000-000000000000",
  "content_type": "<ContentType>",
  "name": "<string>",
  "synopsis": "<string>",
  "release_year": 0,
  "maturity_rating": "<string>",
  "poster_portrait_url": "<string>",
  "poster_landscape_url": "<string>",
  "trailer_manifest_url": null,
  "genres": ["<string>"],
  "cast_members": ["<string>"],
  "directors": ["<string>"]
}
```

**Paginated Catalog Discovery Response:**

```json
{
  "items": [
    {
      "title_id": "00000000-0000-0000-0000-000000000000",
      "content_type": "<ContentType>",
      "name": "<string>",
      "synopsis": "<string>",
      "release_year": 0,
      "maturity_rating": "<string>",
      "poster_portrait_url": "<string>",
      "poster_landscape_url": "<string>",
      "trailer_manifest_url": null,
      "genres": ["<string>"],
      "cast_members": ["<string>"],
      "directors": ["<string>"]
    }
  ],
  "total": 0
}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-9.1 | A public catalog title must include all declared title metadata fields except trailer_manifest_url, which may be null. |
| BR-9.2 | A catalog discovery response must provide both the title item collection and the total count. |

### Process Flow

1. **Obtain Catalog Title Data**: The catalog capability obtains title data, including its ContentType classification and public metadata, from the catalog content domain represented by Community 1.
2. **Construct Public Title Response**: The system populates a CatalogTitle response from source object attributes and serializes the declared identity, metadata, media URLs, and attribution collections.
3. **Handle Trailer Metadata**: The system emits trailer_manifest_url when available and permits a null value when the title has no trailer manifest.
4. **Assemble Discovery Page**: The system places CatalogTitle responses into the items collection and supplies the total count in the CatalogTitlePage response used by Community 0.

## 2. Catalog Title Response Representation

### Business Requirement

The system shall provide a consistent public representation of each catalog title so catalog consumers can identify the title, classify its content, present descriptive and promotional information, and display associated people and genres without exposing persistence-model details. The representation shall support construction from model attributes for use by catalog delivery workflows.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-9.1 | The system shall represent each catalog title with a UUID title identifier and a ContentType classification so consumers can uniquely identify and categorize the returned title; the fields are declared at backend/app/schemas/catalog.py:13-14. | Critical |
| FR-9.2 | The system shall expose the title name, synopsis, release year, and maturity rating in the public catalog-title representation to support title discovery and suitability decisions; the fields are declared at backend/app/schemas/catalog.py:15-18. | High |
| FR-9.3 | The system shall expose portrait and landscape poster URLs and shall permit the trailer manifest URL to be absent when no trailer is available; the media fields are declared at backend/app/schemas/catalog.py:19-21. | High |
| FR-9.4 | The system shall return genres, cast members, and directors as lists of strings so consumers can render classification and contributor metadata for a catalog title; the collection fields are declared at backend/app/schemas/catalog.py:22-24. | High |
| FR-9.5 | The system shall allow CatalogTitle instances to be populated from source-object attributes by enabling Pydantic from_attributes configuration, supporting catalog delivery workflows in Community 0; this configuration is declared at backend/app/schemas/catalog.py:26. | Medium |

### Data Contract Examples

**Catalog Title Response:**

```json
{
  "title_id": "<UUID>",
  "content_type": "<ContentType>",
  "name": "<string>",
  "synopsis": "<string>",
  "release_year": 0,
  "maturity_rating": "<string>",
  "poster_portrait_url": "<string>",
  "poster_landscape_url": "<string>",
  "trailer_manifest_url": "<string or null>",
  "genres": ["<string>"],
  "cast_members": ["<string>"],
  "directors": ["<string>"]
}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-9.1 | A trailer manifest URL may be null, while all other declared CatalogTitle fields are required by the response schema. |
| BR-9.2 | Genres, cast members, and directors are represented as string lists rather than singular values. |

### Process Flow

1. **Obtain Catalog Title Attributes**: The catalog workflow obtains a title source object containing identity, classification, descriptive, media, genre, cast, and director attributes.
2. **Construct Public Title Representation**: The system populates CatalogTitle from the source object's attributes using the enabled from_attributes configuration at backend/app/schemas/catalog.py:26.
3. **Represent Optional Trailer Availability**: The system includes the trailer manifest URL when present or returns null when the title has no trailer manifest, as permitted by backend/app/schemas/catalog.py:21.
4. **Return Consumer-Ready Metadata**: The system returns the typed title representation with its required descriptive fields and contributor lists defined at backend/app/schemas/catalog.py:15-24.

## 3. Paginated Catalog Title Response

### Business Requirement

The system shall provide a paginated catalog discovery response that returns the requested catalog title records together with the total number of matching records, enabling clients to render catalog results and determine pagination state from one consistent response payload.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-9.1 | The system shall return catalog discovery results in an `items` collection whose elements conform to the `CatalogTitle` response model. backend/app/schemas/catalog.py:32 | Critical |
| FR-9.2 | The system shall return a numeric `total` value representing the total catalog result count alongside the page items. backend/app/schemas/catalog.py:33 | Critical |
| FR-9.3 | The system shall represent every item in the paginated response as a catalog title containing its identifier, content type, name, synopsis, release year, maturity rating, media URLs, genres, cast members, and directors. backend/app/schemas/catalog.py:12-25 | High |
| FR-9.4 | The system shall permit a catalog title item to omit its trailer manifest URL by representing `trailer_manifest_url` as nullable. backend/app/schemas/catalog.py:20 | Medium |
| FR-9.5 | The system shall support construction of catalog title response items from object attributes so that the paginated response can serialize title records supplied by the catalog area. backend/app/schemas/catalog.py:27 | High |

### Data Contract Examples

**Paginated Catalog Title Response:**

```json
{
  "items": [
    {
      "title_id": "00000000-0000-0000-0000-000000000000",
      "content_type": "<ContentType>",
      "name": "Example Title",
      "synopsis": "Example synopsis.",
      "release_year": 2026,
      "maturity_rating": "Example rating",
      "poster_portrait_url": "https://example.invalid/poster-portrait",
      "poster_landscape_url": "https://example.invalid/poster-landscape",
      "trailer_manifest_url": null,
      "genres": ["Example genre"],
      "cast_members": ["Example cast member"],
      "directors": ["Example director"]
    }
  ],
  "total": 1
}
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-9.1 | Each paginated result item must conform to the catalog title payload shape. |
| BR-9.2 | The response must include both the current page's `items` collection and the `total` result count. |

### Process Flow

1. **Obtain Catalog Results**: The catalog-serving area obtains the catalog title records that belong in the requested discovery result.
2. **Build Title Response Items**: Each result record is represented as a `CatalogTitle`, including title metadata, artwork URLs, optional trailer manifest URL, and contributor lists.
3. **Assemble Page Response**: The system places the title response items into the `items` collection and sets the corresponding numeric `total` count.
4. **Return Discovery Payload**: The completed `CatalogTitlePage` payload is returned to the client for catalog discovery rendering and pagination decisions.

## 4. Public Schema Package Exports

### Business Requirement

The system shall provide a stable public package interface for catalog response schemas so that consuming areas can import the supported catalog response types without depending on the internal schema module layout. This interface shall expose the catalog title and paginated catalog title response schemas used by Community 0 and Community 1.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-9.1 | The system shall import CatalogTitle and CatalogTitlePage from the catalog schema module when the schemas package is loaded, making those supported schema types available through the package interface. backend/app/schemas/__init__.py:3 | High |
| FR-9.2 | The system shall expose CatalogTitle as a public schema-package symbol for consumers that require the catalog title response schema. backend/app/schemas/__init__.py:3 | High |
| FR-9.3 | The system shall expose CatalogTitlePage as a public schema-package symbol for consumers that require the paginated catalog title response schema. backend/app/schemas/__init__.py:3 | High |
| FR-9.4 | The system shall declare CatalogTitle and CatalogTitlePage as the complete public wildcard-export surface of the schemas package, preventing undeclared imported names from being exported by wildcard imports. backend/app/schemas/__init__.py:5 | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-9.1 | Only CatalogTitle and CatalogTitlePage are designated as public exports from the schemas package. |
| BR-9.2 | Public catalog response schema access shall be provided through the schemas package interface rather than requiring consumers to depend on the catalog schema module directly. |

### Process Flow

1. **Load the Schemas Package**: A consumer loads the app.schemas package to access supported public schema symbols.
2. **Resolve Catalog Schema Imports**: The package imports CatalogTitle and CatalogTitlePage from app.schemas.catalog. backend/app/schemas/__init__.py:3
3. **Publish the Public Interface**: The package publishes CatalogTitle and CatalogTitlePage through its declared __all__ list for wildcard-import behavior. backend/app/schemas/__init__.py:5
4. **Consume Catalog Response Schemas**: Consumers in the catalog-related areas use the exposed schema types as the package-level catalog response schema interface.

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 1 | imports | backend_app_models_catalog_contenttype | backend_app_schemas_catalog | backend/app/schemas/catalog.py:1 |
| Community 1 | uses | backend_app_models_catalog_contenttype | backend_app_schemas_catalog_catalogtitle | backend/app/schemas/catalog.py:10 |
| Community 1 | uses | backend_app_models_catalog_contenttype | backend_app_schemas_catalog_catalogtitlepage | backend/app/schemas/catalog.py:29 |
| Community 0 | imports_from | backend_app_routers_catalog | backend_app_schemas_catalog | backend/app/schemas/catalog.py:1 |
| Community 0 | imports | backend_app_routers_catalog | backend_app_schemas_catalog_catalogtitle | backend/app/schemas/catalog.py:10 |
| Community 0 | imports | backend_app_routers_catalog | backend_app_schemas_catalog_catalogtitlepage | backend/app/schemas/catalog.py:29 |
| Community 1 | imports_from | backend_app_models_catalog | backend_app_schemas_catalog | backend/app/schemas/catalog.py:1 |
| Community 0 | imports_from | backend_app_schemas_catalog | backend_app_services_catalog_service | backend/app/schemas/catalog.py:1 |
| Community 0 | imports | backend_app_schemas_catalog_catalogtitle | backend_app_services_catalog_service | backend/app/schemas/catalog.py:10 |
| Community 0 | imports | backend_app_schemas_catalog_catalogtitlepage | backend_app_services_catalog_service | backend/app/schemas/catalog.py:29 |
| Community 0 | inherits | backend_app_schemas_catalog_catalogtitle | backend_app_schemas_catalog_py_basemodel | backend/app/schemas/catalog.py:10 |
| Community 0 | inherits | backend_app_schemas_catalog_py_basemodel | backend_app_schemas_catalog_catalogtitlepage | backend/app/schemas/catalog.py:29 |

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-9.1 | Expose Public Title Identity and Classification | Critical | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| FR-9.2 | Expose Required Catalog Metadata | High | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| FR-9.3 | Represent Optional Trailer Availability | High | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| FR-9.4 | Expose Title Attribution Collections | High | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| FR-9.5 | Build Responses From Catalog Attributes | High | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| FR-9.6 | Return Paginated Catalog Discovery Results | Critical | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| BR-9.1 | A public catalog title must include all declared title metadata fields except trailer_manifest_url, which may be null. |  | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| BR-9.2 | A catalog discovery response must provide both the title item collection and the total count. |  | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| FR-9.1 | Expose Stable Title Identity and Classification | Critical | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |
| FR-9.2 | Provide Core Catalog Metadata | High | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |
| FR-9.3 | Provide Promotional Media References | High | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |
| FR-9.4 | Provide Genre and Contributor Lists | High | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |
| FR-9.5 | Support Attribute-Based Response Construction | Medium | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |
| BR-9.1 | A trailer manifest URL may be null, while all other declared CatalogTitle fields are required by the response schema. |  | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |
| BR-9.2 | Genres, cast members, and directors are represented as string lists rather than singular values. |  | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |
| FR-9.1 | Return Paginated Catalog Items | Critical | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |
| FR-9.2 | Return Total Result Count | Critical | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |
| FR-9.3 | Provide Complete Title Summary Records | High | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |
| FR-9.4 | Allow Optional Trailer Manifest | Medium | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |
| FR-9.5 | Support Attribute-Based Title Serialization | High | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |
| BR-9.1 | Each paginated result item must conform to the catalog title payload shape. |  | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |
| BR-9.2 | The response must include both the current page's `items` collection and the `total` result count. |  | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |
| FR-9.1 | Import Public Catalog Schema Types | High | [4. Public Schema Package Exports](#4-public-schema-package-exports) |
| FR-9.2 | Expose Catalog Title Response Schema | High | [4. Public Schema Package Exports](#4-public-schema-package-exports) |
| FR-9.3 | Expose Paginated Catalog Title Schema | High | [4. Public Schema Package Exports](#4-public-schema-package-exports) |
| FR-9.4 | Declare Supported Wildcard Exports | Medium | [4. Public Schema Package Exports](#4-public-schema-package-exports) |
| BR-9.1 | Only CatalogTitle and CatalogTitlePage are designated as public exports from the schemas package. |  | [4. Public Schema Package Exports](#4-public-schema-package-exports) |
| BR-9.2 | Public catalog response schema access shall be provided through the schemas package interface rather than requiring consumers to depend on the catalog schema module directly. |  | [4. Public Schema Package Exports](#4-public-schema-package-exports) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| backend_app_schemas_catalog | backend/app/schemas/catalog.py | 1 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| backend_app_schemas_catalog_catalogtitle | backend/app/schemas/catalog.py | 10 | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |
| backend_app_schemas_catalog_catalogtitlepage | backend/app/schemas/catalog.py | 29 | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |
| backend_app_schemas_init | backend/app/schemas/__init__.py | 1 | [4. Public Schema Package Exports](#4-public-schema-package-exports) |
