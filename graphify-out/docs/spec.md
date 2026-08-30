# Business and Functional Requirements: developer

## Contents

- [Overview](#overview)
- [External dependencies](#external-dependencies)
  - [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure)
  - [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization)
  - [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup)
  - [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration)
  - [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration)
  - [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration)
- [Community 5](#community-5)
  - [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration)
  - [Related topics](#related-topics)
- [Community 6](#community-6)
  - [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration)
  - [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution)
  - [3. Browser Automation Test Execution](#3-browser-automation-test-execution)
  - [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests)
  - [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification)
  - [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing)
  - [7. React Type Definition Provisioning](#7-react-type-definition-provisioning)
  - [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning)
  - [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling)
  - [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution)
  - [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution)
  - [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution)
  - [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution)
  - [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution)
  - [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution)
  - [Related topics](#related-topics-1)
- [Community 3](#community-3)
  - [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy)
  - [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability)
  - [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage)
- [Community 7](#community-7)
  - [1. Environment-Based Application Settings](#1-environment-based-application-settings)
  - [2. Application Configuration Loading](#2-application-configuration-loading)
  - [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage)
  - [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation)
  - [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure)
  - [6. CORS Origin List Normalization](#6-cors-origin-list-normalization)
  - [Related topics](#related-topics-2)
- [Community 1](#community-1)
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
  - [Related topics](#related-topics-3)
- [Community 4](#community-4)
  - [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning)
  - [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly)
  - [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization)
  - [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation)
  - [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination)
  - [6. Development Schema Creation](#6-development-schema-creation)
  - [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal)
  - [8. Service Health Status Reporting](#8-service-health-status-reporting)
  - [Related topics](#related-topics-4)
- [Community 10](#community-10)
  - [1. Catalog Repository Session Initialization](#1-catalog-repository-session-initialization)
  - [Related topics](#related-topics-5)
- [Community 11](#community-11)
  - [1. Catalog Title Lookup](#1-catalog-title-lookup)
  - [Related topics](#related-topics-6)
- [Community 12](#community-12)
  - [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval)
  - [Related topics](#related-topics-7)
- [Community 9](#community-9)
  - [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition)
  - [2. Catalog Title Response Representation](#2-catalog-title-response-representation)
  - [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response)
  - [4. Public Schema Package Exports](#4-public-schema-package-exports)
  - [Related topics](#related-topics-8)
- [Community 8](#community-8)
  - [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification)
  - [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination)
  - [3. Pagination Bound Validation](#3-pagination-bound-validation)
  - [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling)
  - [5. Database-Independent Health Availability](#5-database-independent-health-availability)
- [Community 0](#community-0)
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
  - [Related topics](#related-topics-9)
- [Community 2](#community-2)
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
  - [Related topics](#related-topics-10)
- [Appendix A — Topic index](#appendix-a-topic-index)
- [Appendix B — Requirement ID index](#appendix-b-requirement-id-index)
- [Appendix C — Source citations](#appendix-c-source-citations)

## Overview

Lantern provides a streaming catalog experience in which published titles can be discovered through stable HTTP contracts and presented through a typed frontend. The product shall establish a reliable backend runtime that initializes its resources, loads configuration from the environment, prepares catalog data for development, and exposes catalog discovery capabilities with health visibility.

Catalog discovery shall be founded on declarative persistence definitions, repository access, service-level retrieval, and public response schemas. The system shall return only the catalog information permitted by publication rules, support bounded pagination, and provide predictable behavior when requested titles are unavailable. Automated verification shall protect these public behaviors independently of database availability where applicable.

Protected playback shall build on catalog availability and account context. The system shall initialize playback sessions only for entitled viewers, enforce maturity and concurrent-stream controls, validate playback tokens, and maintain session liveness so that access decisions remain enforceable throughout playback.

The frontend shall provide a maintainable catalog-browsing experience through a defined package baseline, development and testing tooling, strict TypeScript compilation settings, typed API retrieval, loading-state handling, and reusable title presentation. Together, these requirements enable users to find eligible titles and progress into protected playback while allowing teams to develop, validate, and operate the application consistently.

# External dependencies

This area owns package exposure, test-environment initialization, and build-tool type integration for the Lantern catalog application. It establishes the minimal configuration required for backend tests and frontend Vite/Vitest tooling to resolve their external dependencies consistently. It also defines the entry-point conventions that allow application and test modules to be discovered.

### Slice relationships

```mermaid
flowchart TD
  backend_app_init["app/__init__.py"] -->|rationale_for| backend_app_init_rationale_1["backend_app_init_rationale_1"]
  backend_tests_init["tests/__init__.py"] -->|rationale_for| backend_tests_init_rationale_1["backend_tests_init_rationale_1"]
```

## 1. Catalog Application Package Exposure

### Business Requirement

The system shall expose the Lantern catalog application as a Python package so that supported runtime and integration environments can identify and import the catalog application namespace consistently. The package-level module shall communicate its intended purpose as the Lantern catalog application package, as established by backend/app/__init__.py:1.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall provide the Lantern catalog application through the app package module so that consumers can resolve the application package namespace, as evidenced by the package module at backend/app/__init__.py:1. | High |
| FR-1.2 | The system shall declare that the package exposes the Lantern catalog application package through the module documentation string at backend/app/__init__.py:1. | Medium |
| FR-1.3 | The system shall keep the package initialization limited to the declared package-exposure purpose and shall not require undocumented initialization behavior, as the only supplied package-level statement is the documentation string at backend/app/__init__.py:1. | High |
| FR-1.4 | The system shall preserve the Lantern catalog application identity in the package-level documentation so that maintainers and consumers can distinguish the package's intended responsibility, as stated at backend/app/__init__.py:1. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | The package-level module represents the Lantern catalog application package, as declared at backend/app/__init__.py:1. |

### Process Flow

1. **Resolve Package Namespace**: A runtime or integration resolves the app package as the entry namespace for the Lantern catalog application.
2. **Load Package Module**: The Python runtime loads backend/app/__init__.py when the app package is imported.
3. **Expose Application Purpose**: The loaded package module identifies itself as exposing the Lantern catalog application package through its module documentation string at backend/app/__init__.py:1.

## 2. Catalog Service and API Test Package Initialization

### Business Requirement

The system shall provide a dedicated test-package boundary for catalog service and API tests so that verification assets for these capabilities are maintained together and are clearly identified by their declared package purpose.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall declare that the test package contains catalog service and API tests, establishing the package's intended verification scope (backend/tests/__init__.py:1). | High |
| FR-1.2 | The system shall maintain catalog service tests within the declared test package scope (backend/tests/__init__.py:1). | High |
| FR-1.3 | The system shall maintain catalog API tests within the declared test package scope (backend/tests/__init__.py:1). | High |
| FR-1.4 | The system shall treat catalog service tests and catalog API tests as the supported test categories for this package, as declared by the package documentation (backend/tests/__init__.py:1). | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | This package is designated for catalog service and API tests. |

### Process Flow

1. **Identify Test Package Scope**: The test package declares that its purpose is to contain catalog service and API tests.
2. **Place Catalog Service Tests**: Tests that verify catalog service behavior are maintained within the declared package scope.
3. **Place Catalog API Tests**: Tests that verify catalog API behavior are maintained within the same declared package scope.

## 3. Frontend DOM Matcher Test Environment Setup

### Business Requirement

The system shall establish a consistent frontend test environment that provides DOM-specific assertions and resets rendered React test state after every test, so that tests can verify user-facing DOM behavior without state leaking between test cases.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall load the Testing Library Jest DOM integration for Vitest so frontend tests can use DOM-oriented matcher assertions. frontend/src/test-setup.ts:1 | High |
| FR-1.2 | The system shall use the cleanup operation supplied by React Testing Library to dispose of rendered test components and associated test state. frontend/src/test-setup.ts:2 | High |
| FR-1.3 | The system shall register cleanup as an after-each-test action through the Vitest lifecycle hook. frontend/src/test-setup.ts:3, frontend/src/test-setup.ts:5 | Critical |
| FR-1.4 | The system shall invoke React Testing Library cleanup after each test execution so rendered DOM content from one test shall not remain available to a subsequent test. frontend/src/test-setup.ts:5 | Critical |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | Frontend tests shall be isolated by clearing React Testing Library render state after every test. |

### Process Flow

1. **Load Test Setup**: The test environment loads the DOM matcher integration for Vitest before frontend test assertions execute.
2. **Execute Frontend Test**: A frontend test renders and evaluates React UI behavior using React Testing Library and the configured DOM matchers.
3. **Run After-Each Hook**: After the test completes, Vitest invokes the registered afterEach callback.
4. **Dispose Rendered State**: The callback invokes React Testing Library cleanup to remove rendered test content before the next test runs.

## 4. Vite Client Type Environment Integration

### Business Requirement

The system shall provide the Vite client type environment to frontend TypeScript compilation so that client-side code can use Vite-provided declarations consistently and receive compile-time validation for supported Vite client APIs. This integration shall be established through the Vite client type reference declared in frontend/src/vite-env.d.ts:1.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall declare a TypeScript triple-slash type reference to the vite/client package in the frontend client environment declaration file, as specified by /// <reference types="vite/client" /> in frontend/src/vite-env.d.ts:1. | Critical |
| FR-1.2 | The system shall make ambient type declarations supplied by the referenced vite/client package available when TypeScript processes the frontend client environment declaration file, as established by the types="vite/client" reference in frontend/src/vite-env.d.ts:1. | High |
| FR-1.3 | The system shall enable frontend TypeScript validation against the Vite client type package rather than relying on untyped Vite client usage, as required by the explicit Vite client type reference in frontend/src/vite-env.d.ts:1. | High |
| FR-1.4 | The system shall preserve the vite/client type reference in the frontend environment declaration file so that Vite client declarations remain available to frontend compilation, as specified in frontend/src/vite-env.d.ts:1. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | The frontend client type environment shall source Vite client declarations through the vite/client package reference defined in frontend/src/vite-env.d.ts:1. |

### Process Flow

1. **Environment Declaration Processing**: TypeScript processes the frontend environment declaration file during frontend type analysis.
2. **Vite Client Type Resolution**: The triple-slash directive requests type declarations from the vite/client package, as declared in frontend/src/vite-env.d.ts:1.
3. **Client Type Availability**: The resolved Vite client declarations become available for validation of frontend TypeScript code that depends on supported Vite client types.

## 5. Frontend Build Environment Configuration

### Business Requirement

The system shall configure the React frontend development environment so that the application uses the React build plugin and routes development API requests through a configurable backend proxy. This enables frontend developers to run the application locally while directing `/api` traffic to the configured service endpoint without changing application request paths.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall receive the active Vite build mode and use it to load environment values for the frontend configuration. Cite frontend/vite.config.ts:5-6. | High |
| FR-1.2 | The system shall load only environment variables prefixed with `VITE_` from the project root when constructing the development configuration. Cite frontend/vite.config.ts:6. | High |
| FR-1.3 | The system shall register the React Vite plugin so that the frontend build environment supports React application development. Cite frontend/vite.config.ts:2 and frontend/vite.config.ts:9. | Critical |
| FR-1.4 | The system shall proxy development-server requests whose path begins with `/api` to the configured backend target. Cite frontend/vite.config.ts:11-14. | Critical |
| FR-1.5 | The system shall use `VITE_PROXY_TARGET` as the API proxy target when it is defined and shall otherwise use `http://localhost:8000` as the default target. Cite frontend/vite.config.ts:13. | High |
| FR-1.6 | The system shall enable origin changes for proxied `/api` requests so that the proxy sends requests using the configured target origin. Cite frontend/vite.config.ts:14. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | The configured `VITE_PROXY_TARGET` takes precedence over the local default backend target. |
| BR-1.2 | Only requests under the `/api` path are subject to development-server proxying. |

### Process Flow

1. **Receive Development Mode**: Vite invokes the configuration factory with the active build mode.
2. **Load Frontend Environment Values**: The configuration loads project-root environment values available under the `VITE_` prefix for the active mode.
3. **Register React Support**: The configuration enables the React plugin for the frontend build environment.
4. **Select Backend Proxy Target**: The configuration selects `VITE_PROXY_TARGET` when present or falls back to `http://localhost:8000`.
5. **Forward API Requests**: The development server forwards `/api` requests to the selected backend target with target-origin handling enabled.

## 6. Frontend Test Runner Configuration

### Business Requirement

The system shall provide a consistent component-test runner configuration that executes React tests in a browser-like environment, applies shared test initialization, selects supported test files, and prevents end-to-end tests from being included in the component-test run.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-1.1 | The system shall load the React plugin when initializing the test runner so that React component tests are processed using the configured React integration. frontend/vitest.config.ts:6 | High |
| FR-1.2 | The system shall execute configured tests in the jsdom environment to provide browser-like behavior for component tests. frontend/vitest.config.ts:8 | Critical |
| FR-1.3 | The system shall load ./src/test-setup.ts before test execution so that shared test initialization is applied consistently. frontend/vitest.config.ts:9 | High |
| FR-1.4 | The system shall include TypeScript React test files matching src/**/*.test.tsx in the configured test run. frontend/vitest.config.ts:10 | High |
| FR-1.5 | The system shall exclude files under e2e/** from the configured test run so that end-to-end tests are not executed as component tests. frontend/vitest.config.ts:11 | Critical |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-1.1 | Only files matching src/**/*.test.tsx are selected for this test configuration. |
| BR-1.2 | Files under e2e/** are excluded even when they are otherwise available to the test runner. |

### Process Flow

1. **Load Test Runner Configuration**: The test runner loads the exported configuration created through defineConfig.
2. **Enable React Processing**: The configuration initializes the React plugin before configured tests are processed.
3. **Initialize the Test Environment**: The runner creates a jsdom environment and loads ./src/test-setup.ts before executing selected tests.
4. **Select Eligible Test Files**: The runner includes files matching src/**/*.test.tsx and excludes files under e2e/**.
5. **Execute Component Tests**: The runner executes the remaining selected React component tests in the initialized browser-like environment.

# Community 5

This area owns the frontend package manifest that defines the application identity, package visibility, runtime tooling, and primary development commands. It establishes the React and Vite dependency baseline used to build, serve, and test the frontend. It also exposes additional browser-test commands documented by Community 0 and development dependencies documented by Community 6.

### Slice relationships

```mermaid
flowchart TD
  frontend_package["package.json"] -->|contains| frontend_package_dependencies["frontend_package_dependencies"]
  frontend_package["package.json"] -->|contains| frontend_package_name["frontend_package_name"]
  frontend_package["package.json"] -->|contains| frontend_package_private["frontend_package_private"]
  frontend_package["package.json"] -->|contains| frontend_package_scripts["frontend_package_scripts"]
  frontend_package["package.json"] -->|contains| frontend_package_type["frontend_package_type"]
  frontend_package["package.json"] -->|contains| frontend_package_version["frontend_package_version"]
  frontend_package_scripts["frontend_package_scripts"] -->|contains| frontend_package_scripts_build["frontend_package_scripts_build"]
  frontend_package_scripts["frontend_package_scripts"] -->|contains| frontend_package_scripts_dev["frontend_package_scripts_dev"]
  frontend_package_scripts["frontend_package_scripts"] -->|contains| frontend_package_scripts_test["frontend_package_scripts_test"]
  frontend_package_dependencies["frontend_package_dependencies"] -->|contains| frontend_package_dependencies_react["frontend_package_dependencies_react"]
  frontend_package_dependencies["frontend_package_dependencies"] -->|contains| frontend_package_dependencies_react_dom["frontend_package_dependencies_react_dom"]
  frontend_package_dependencies["frontend_package_dependencies"] -->|contains| frontend_package_dependencies_react_router_dom["frontend_package_dependencies_react_router_dom"]
  frontend_package_dependencies["frontend_package_dependencies"] -->|contains| frontend_package_dependencies_vite["frontend_package_dependencies_vite"]
  frontend_package_dependencies["frontend_package_dependencies"] -->|contains| frontend_package_dependencies_vitejs_plugin_react["frontend_package_dependencies_vitejs_plugin_react"]
  frontend_package_dependencies_vitejs_plugin_react["frontend_package_dependencies_vitejs_plugin_react"] -->|imports| vitejs_plugin_react["vitejs_plugin_react"]
  frontend_package_dependencies_react["frontend_package_dependencies_react"] -->|imports| react["react"]
  frontend_package_dependencies_react_dom["frontend_package_dependencies_react_dom"] -->|imports| react_dom["react_dom"]
  frontend_package_dependencies_react_router_dom["frontend_package_dependencies_react_router_dom"] -->|imports| react_router_dom["react_router_dom"]
  frontend_package_dependencies_vite["frontend_package_dependencies_vite"] -->|imports| vite["vite"]
```

## 1. Frontend Build, Development, and Dependency Configuration

### Business Requirement

The system shall provide a private frontend package with repeatable development, production build, unit-test, end-to-end-test, and browser-installation commands so that engineers can develop and validate the Lantern Catalog frontend using the declared React, Vite, TypeScript, Vitest, and Playwright toolchain.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-5.1 | The system shall provide a development command that invokes Vite through the `dev` script to support local frontend development. Cite frontend/package.json:7. | High |
| FR-5.2 | The system shall run TypeScript validation without emitting files before invoking the Vite production build through the `build` script. Cite frontend/package.json:8. | Critical |
| FR-5.3 | The system shall execute the Vitest test suite in run mode through the `test` script. Cite frontend/package.json:9. | High |
| FR-5.4 | The system shall execute Playwright end-to-end tests through the locally installed Playwright CLI when the `test:e2e` script is invoked. Cite frontend/package.json:10. | High |
| FR-5.5 | The system shall provide an `install:e2e-browser` script that installs Chromium through the locally installed Playwright CLI before browser-based end-to-end testing. Cite frontend/package.json:11. | Medium |
| FR-5.6 | The system shall declare the React, React DOM, React Router DOM, Vite, and Vite React plugin runtime dependencies with explicit versions to establish the frontend runtime toolchain. Cite frontend/package.json:14-18. | High |
| FR-5.7 | The system shall declare Playwright, Testing Library, jsdom, TypeScript, and Vitest development dependencies with explicit versions to support browser testing, component testing, type checking, and unit testing. Cite frontend/package.json:21-28. | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-5.1 | The frontend package must remain private and shall not be configured as a publishable package. Cite frontend/package.json:3. |
| BR-5.2 | The frontend package shall use ECMAScript module semantics. Cite frontend/package.json:5. |

### Process Flow

1. **Start Local Development**: An engineer invokes the `dev` script, and the package runs the Vite development command.
2. **Validate and Build the Frontend**: An engineer invokes the `build` script, and the package first runs TypeScript with `--noEmit` and then runs the Vite production build.
3. **Run Unit Tests**: An engineer invokes the `test` script, and the package runs the Vitest suite in non-interactive run mode.
4. **Prepare Browser Testing**: Before browser-based testing, an engineer invokes `install:e2e-browser`, and the locally installed Playwright CLI installs Chromium.
5. **Run End-to-End Tests**: An engineer invokes `test:e2e`, and the package executes Playwright tests through the locally installed CLI.

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 6 | contains | frontend_package | frontend_package_devdependencies | frontend/package.json:1 |
| Community 0 | contains | frontend_package_scripts | frontend_package_scripts_install_e2e_browser | frontend/package.json:6 |
| Community 0 | contains | frontend_package_scripts | frontend_package_scripts_test_e2e | frontend/package.json:6 |

# Community 6

This topic defines the frontend development and testing toolchain declared in `frontend/package.json:20`. It covers browser automation, component testing, DOM assertions, user-interaction simulation, TypeScript compilation, React type definitions, and the DOM environment needed to execute frontend tests. The declarations support the frontend package described by Community 5.

### Slice relationships

```mermaid
flowchart TD
  frontend_package_devdependencies["devDependencies"] -->|contains| frontend_package_devdependencies_jsdom["jsdom"]
  frontend_package_devdependencies["devDependencies"] -->|contains| frontend_package_devdependencies_playwright_test["@playwright/test"]
  frontend_package_devdependencies["devDependencies"] -->|contains| frontend_package_devdependencies_testing_library_jest_dom["@testing-library/jest-dom"]
  frontend_package_devdependencies["devDependencies"] -->|contains| frontend_package_devdependencies_testing_library_react["@testing-library/react"]
  frontend_package_devdependencies["devDependencies"] -->|contains| frontend_package_devdependencies_testing_library_user_event["@testing-library/user-event"]
  frontend_package_devdependencies["devDependencies"] -->|contains| frontend_package_devdependencies_types_react["@types/react"]
  frontend_package_devdependencies["devDependencies"] -->|contains| frontend_package_devdependencies_types_react_dom["@types/react-dom"]
  frontend_package_devdependencies["devDependencies"] -->|contains| frontend_package_devdependencies_typescript["typescript"]
  frontend_package_devdependencies["devDependencies"] -->|contains| frontend_package_devdependencies_vitest["vitest"]
  frontend_package_devdependencies_playwright_test["@playwright/test"] -->|imports| playwright_test["@playwright/test"]
  frontend_package_devdependencies_testing_library_jest_dom["@testing-library/jest-dom"] -->|imports| testing_library_jest_dom["@testing-library/jest-dom"]
  frontend_package_devdependencies_testing_library_react["@testing-library/react"] -->|imports| testing_library_react["@testing-library/react"]
  frontend_package_devdependencies_testing_library_user_event["@testing-library/user-event"] -->|imports| testing_library_user_event["@testing-library/user-event"]
  frontend_package_devdependencies_types_react["@types/react"] -->|imports| types_react["types_react"]
  frontend_package_devdependencies_types_react_dom["@types/react-dom"] -->|imports| types_react_dom["types_react_dom"]
  frontend_package_devdependencies_jsdom["jsdom"] -->|imports| jsdom["jsdom"]
  frontend_package_devdependencies_typescript["typescript"] -->|imports| typescript["typescript"]
  frontend_package_devdependencies_vitest["vitest"] -->|imports| vitest["vitest"]
```

### Area flow

```mermaid
flowchart TD
  frontend_package_devdependencies --> frontend_package_devdependencies_playwright_test
  frontend_package_devdependencies --> frontend_package_devdependencies_testing_library_react
  frontend_package_devdependencies --> frontend_package_devdependencies_testing_library_jest_dom
  frontend_package_devdependencies --> frontend_package_devdependencies_testing_library_user_event
  frontend_package_devdependencies --> frontend_package_devdependencies_jsdom
  frontend_package_devdependencies --> frontend_package_devdependencies_typescript
  frontend_package_devdependencies --> frontend_package_devdependencies_vitest
  frontend_package_devdependencies_playwright_test --> playwright_test
  frontend_package_devdependencies_testing_library_react --> testing_library_react
  frontend_package_devdependencies_testing_library_jest_dom --> testing_library_jest_dom
  frontend_package_devdependencies_testing_library_user_event --> testing_library_user_event
  frontend_package_devdependencies_jsdom --> jsdom
```

## 1. Frontend Development and Test Toolchain Declaration

### Business Requirement

The system shall declare a version-pinned frontend development and test toolchain so that developers and automated pipelines can type-check, unit-test, browser-test, and install the required Chromium browser consistently before delivering frontend changes. The declaration shall provide the testing libraries, DOM environment, TypeScript compiler, unit-test runner, and browser-test runner required by the frontend package.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @playwright/test version 1.49.1 as a development dependency to provide the browser-test runner used by the frontend test workflow. Cite frontend/package.json:21. | High |
| FR-6.2 | The system shall declare vitest version 2.1.8 as a development dependency so that the test command can execute frontend unit tests. Cite frontend/package.json:29. | High |
| FR-6.3 | The system shall declare jsdom version 25.0.1 as a development dependency to provide a DOM-compatible environment for frontend tests. Cite frontend/package.json:27. | High |
| FR-6.4 | The system shall declare @testing-library/react version 16.1.0 and @testing-library/user-event version 14.5.2 as development dependencies so that tests can render React components and exercise user interactions. Cite frontend/package.json:23 and frontend/package.json:24. | High |
| FR-6.5 | The system shall declare typescript version 5.7.2 together with @types/react version 18.3.12 and @types/react-dom version 18.3.1 as development dependencies to support frontend type checking. Cite frontend/package.json:25, frontend/package.json:26, and frontend/package.json:28. | Critical |
| FR-6.6 | The system shall declare @testing-library/jest-dom version 6.6.3 as a development dependency to provide DOM-focused assertions for frontend tests. Cite frontend/package.json:22. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | Development and test tool versions shall be explicitly pinned in the frontend package declaration rather than left unspecified. |
| BR-6.2 | Browser testing shall use the Chromium installation workflow associated with the declared Playwright test package. |

### Process Flow

1. **Resolve development tooling**: Package installation resolves the version-pinned development dependencies, including the TypeScript compiler, Vitest, jsdom, React testing libraries, and Playwright.
2. **Run type and unit checks**: The frontend build workflow invokes TypeScript without emitting output, and the test workflow runs Vitest against the declared unit-test tooling. Cite frontend/package.json:8 and frontend/package.json:9.
3. **Install browser test runtime**: Before browser tests run, the browser installation workflow invokes the Playwright command-line interface to install Chromium. Cite frontend/package.json:11.
4. **Execute browser tests**: The end-to-end test workflow invokes the Playwright command-line interface using the declared @playwright/test dependency. Cite frontend/package.json:10 and frontend/package.json:21.

## 2. DOM Environment for Frontend Test Execution

### Business Requirement

The system shall provide a version-pinned DOM implementation as a development-only dependency so that frontend tests can execute browser-like DOM interactions without making the DOM environment part of the production runtime package. This supports the frontend test workflow executed by Vitest while keeping test infrastructure scoped to development.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare jsdom version 25.0.1 as the DOM environment dependency for frontend test execution in frontend/package.json:27. | High |
| FR-6.2 | The system shall place jsdom in devDependencies so that the DOM test environment is installed for development and test workflows rather than declared as a production dependency, as shown in frontend/package.json:20 and frontend/package.json:27. | High |
| FR-6.3 | The system shall provide the test command "vitest run" for non-interactive frontend test execution, enabling the installed DOM environment to be used by the frontend test workflow as defined in frontend/package.json:9. | High |
| FR-6.4 | The system shall retain React Testing Library as development tooling alongside jsdom so that frontend tests can exercise React user-interface behavior against an available DOM implementation, as declared in frontend/package.json:23 and frontend/package.json:27. | Medium |
| FR-6.5 | The system shall retain jest-dom as development tooling alongside jsdom so that frontend tests can use DOM-oriented assertions during the Vitest test workflow, as declared in frontend/package.json:22, frontend/package.json:27, and frontend/package.json:9. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | jsdom shall remain a development dependency and shall not be moved into the production dependencies list. |
| BR-6.2 | The DOM environment version shall be pinned to 25.0.1 unless the package manifest is intentionally updated. |

### Process Flow

1. **Install Frontend Development Dependencies**: The frontend package installation resolves the jsdom development dependency at version 25.0.1 from frontend/package.json:27.
2. **Invoke the Frontend Test Workflow**: A developer or automation process runs the configured "test" script, which invokes "vitest run" as defined in frontend/package.json:9.
3. **Execute DOM-Oriented Tests**: The test tooling has jsdom, React Testing Library, and jest-dom available as declared development dependencies in frontend/package.json:22, frontend/package.json:23, and frontend/package.json:27.

## 3. Browser Automation Test Execution

### Business Requirement

The system shall provide a repeatable browser automation test capability through the @playwright/test development dependency so that end-to-end behavior can be executed separately from the standard Vitest test command. The capability shall provide an explicit Chromium browser installation command before browser-based tests are run, ensuring that required browser tooling is available for the configured test runner.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @playwright/test version 1.49.1 as a development dependency to provide the browser automation test runner. frontend/package.json:21 | Critical |
| FR-6.2 | The system shall expose a test:e2e script that executes the Playwright test CLI with the test command. frontend/package.json:10 | Critical |
| FR-6.3 | The system shall expose an install:e2e-browser script that invokes the Playwright test CLI to install Chromium before browser automation tests require that browser. frontend/package.json:11 | High |
| FR-6.4 | The system shall maintain browser automation execution as the test:e2e script and shall maintain the standard test script as vitest run, allowing end-to-end tests to be invoked independently from the unit test suite. frontend/package.json:9; frontend/package.json:10 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | Browser automation tests require the Playwright-provisioned Chromium installation command to be available when Chromium is not already installed. |
| BR-6.2 | The browser automation runner version shall remain pinned to @playwright/test 1.49.1 as declared by the development dependency. |

### Process Flow

1. **Install Browser Runtime**: A developer or automation environment invokes install:e2e-browser, which runs the Playwright CLI install chromium command to provision Chromium for browser tests. frontend/package.json:11
2. **Invoke End-to-End Testing**: The test:e2e script invokes node with the installed @playwright/test CLI and passes the test command to start browser automation test execution. frontend/package.json:10
3. **Execute Tests Independently**: Browser automation tests run through test:e2e, while the standard test command continues to run vitest run, preserving separate invocation paths for end-to-end and unit testing. frontend/package.json:9; frontend/package.json:10

## 4. DOM Assertion Support for Component Tests

### Business Requirement

The system shall provide the @testing-library/jest-dom development dependency so that frontend component tests can use DOM-oriented assertion support during test execution without adding this test-only library to the production dependency set. The declared dependency version shall remain reproducible for development and test environments as specified in frontend/package.json:22.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @testing-library/jest-dom as a frontend development dependency to make DOM assertion support available to component-test tooling, as specified in frontend/package.json:22. | High |
| FR-6.2 | The system shall resolve @testing-library/jest-dom at version 6.6.3 to provide a reproducible declared assertion-library version across development and test installations, as specified in frontend/package.json:22. | High |
| FR-6.3 | The system shall keep @testing-library/jest-dom in the devDependencies manifest section rather than the production dependencies section, because the package manifest classifies the library as development tooling in frontend/package.json:22. | Medium |
| FR-6.4 | The system shall make the declared DOM assertion library available to the frontend test environment when the test suite is invoked through the Vitest run command defined in frontend/package.json:9 and the library declaration in frontend/package.json:22. | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | The frontend test assertion library version shall be declared as 6.6.3 for @testing-library/jest-dom, as specified in frontend/package.json:22. |

### Process Flow

1. **Read Development Dependency Manifest**: The development environment reads the frontend devDependencies declaration and identifies @testing-library/jest-dom as required test tooling in frontend/package.json:22.
2. **Resolve Declared Assertion Package**: The package installation process resolves @testing-library/jest-dom using the declared 6.6.3 version in frontend/package.json:22.
3. **Invoke Frontend Test Command**: A test execution invokes the configured test command, which runs Vitest through "vitest run" as declared in frontend/package.json:9.
4. **Provide Assertion Dependency to Tests**: The installed development dependency is available for frontend test setup or test code that imports and configures DOM assertion support, based on its declaration in frontend/package.json:22.

## 5. React Component Rendering and Verification

### Business Requirement

The system shall provide React component rendering and verification tooling during development so that frontend behavior can be exercised through component-focused tests before release. The tooling shall be available as a development-only package dependency at the declared version to support consistent test execution across developer and automation environments (frontend/package.json:23).

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @testing-library/react as a development dependency so that React component rendering and verification utilities are available to the frontend test environment (frontend/package.json:23). | High |
| FR-6.2 | The system shall use @testing-library/react version 16.1.0 to provide a defined dependency version for component rendering and verification work (frontend/package.json:23). | High |
| FR-6.3 | The system shall maintain @testing-library/react in the development dependency set rather than the production dependency set because the package supports test execution rather than runtime application delivery (frontend/package.json:23). | Medium |
| FR-6.4 | The system shall make the declared @testing-library/react package available for authoring tests that render React components and verify their observable behavior in the frontend test environment (frontend/package.json:23). | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | React component rendering and verification tooling is maintained as a development dependency at version 16.1.0 (frontend/package.json:23). |

### Process Flow

1. **Resolve Test Tooling Dependency**: The package manager reads the frontend development dependency declaration and resolves @testing-library/react version 16.1.0 for the development environment (frontend/package.json:23).
2. **Prepare Component Test Environment**: The frontend test environment makes the installed React testing utilities available to test authors for component-focused verification (frontend/package.json:23).
3. **Render and Verify Components**: A component test uses the available testing utilities to render a React component and verify its observable behavior before the frontend change is accepted (frontend/package.json:23).

## 6. Simulated User Interaction Testing

### Business Requirement

The system shall provide a development-only library for simulating user interactions in frontend tests so that engineers can validate user-driven behavior without making the library a production runtime dependency. The dependency shall be declared at a fixed version to provide a consistent testing toolchain across development and automated test environments (frontend/package.json:24).

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @testing-library/user-event as a development dependency for simulated user interaction testing (frontend/package.json:24). | High |
| FR-6.2 | The system shall require version 14.5.2 of @testing-library/user-event to keep the simulated interaction testing library version consistent across dependency installations (frontend/package.json:24). | High |
| FR-6.3 | The system shall place @testing-library/user-event in devDependencies rather than dependencies so that simulated user interaction tooling is installed for development and testing rather than declared as an application runtime requirement (frontend/package.json:24). | Medium |
| FR-6.4 | The system shall make @testing-library/user-event available to frontend test authors after development dependencies are installed, enabling tests to simulate user-driven interactions using the declared library version (frontend/package.json:24). | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | Simulated user interaction tooling shall use the declared @testing-library/user-event version 14.5.2 until the package manifest is intentionally updated (frontend/package.json:24). |

### Process Flow

1. **Read Development Dependency Declaration**: The dependency installation process reads the devDependencies entry that declares @testing-library/user-event version 14.5.2 (frontend/package.json:24).
2. **Install Test Tooling**: A development dependency installation resolves and installs the declared user interaction testing library for use by the frontend test environment.
3. **Author Simulated Interaction Tests**: Frontend test authors use the installed library when a test needs to simulate user-driven interactions; the package manifest establishes the available library and version (frontend/package.json:24).
4. **Run Frontend Tests**: The frontend test environment executes tests that elect to use the installed simulated user interaction library as part of the development toolchain.

## 7. React Type Definition Provisioning

### Business Requirement

The system shall provision the React TypeScript declaration package as a development dependency so that TypeScript can type-check React source during frontend development and the build workflow, reducing integration errors between the installed React runtime and authored React components.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @types/react version 18.3.12 as a development dependency to make React type declarations available to frontend development and TypeScript compilation, as specified in frontend/package.json:25. | High |
| FR-6.2 | The system shall pin @types/react to the explicit version 18.3.12 rather than an unbounded version range so that installed React declarations remain reproducible, as specified in frontend/package.json:25. | High |
| FR-6.3 | The system shall make the declared React type package available when the frontend build runs TypeScript without emitting files, supporting compile-time validation before Vite produces a build, as configured by the build script in frontend/package.json:8 and the @types/react dependency in frontend/package.json:25. | High |
| FR-6.4 | The system shall maintain @types/react under devDependencies so that React declaration files support development and build tooling without being designated as a production runtime dependency, as specified in frontend/package.json:20-25. | Medium |
| FR-6.5 | The system shall manage React type declarations within the frontend package configuration, enabling the dependency-management capability documented by Community 5 to install the declaration package alongside the frontend development toolchain, as specified in frontend/package.json:20-25. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | React type declarations are a development dependency and shall not be treated as a production runtime package. |
| BR-6.2 | The React declaration package version shall remain explicitly specified as 18.3.12. |

### Process Flow

1. **Install Frontend Development Dependencies**: The frontend package manager reads the devDependencies section and installs @types/react at version 18.3.12 for local development and build environments.
2. **Resolve React Type Declarations**: When TypeScript analyzes frontend React source, it resolves the installed declarations supplied by @types/react.
3. **Validate Before Build Output**: The build workflow runs tsc --noEmit to validate TypeScript before Vite builds the frontend artifacts, using the installed React declarations during type checking.

## 8. React DOM Type Definition Provisioning

### Business Requirement

The system shall provide React DOM TypeScript definitions during frontend development and build validation so that code using React DOM APIs is type-checked against the selected React DOM release before the application is packaged.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @types/react-dom as a development dependency so that React DOM type declarations are available to frontend development and TypeScript tooling. frontend/package.json:26 | High |
| FR-6.2 | The system shall resolve @types/react-dom at version 18.3.1 to provide a deterministic React DOM type-definition version. frontend/package.json:26 | High |
| FR-6.3 | The system shall use React DOM type definitions at version 18.3.1 alongside the react-dom runtime dependency at version 18.3.1, preventing an intentional version mismatch between the declared runtime package and its declared type package. frontend/package.json:15; frontend/package.json:26 | High |
| FR-6.4 | The system shall run TypeScript validation with tsc --noEmit before executing vite build, so frontend type errors, including React DOM typing errors, prevent completion of the build workflow. frontend/package.json:8 | Critical |
| FR-6.5 | The system shall declare @types/react at version 18.3.12 together with @types/react-dom so TypeScript tooling can resolve both React and React DOM declaration packages used by the frontend. frontend/package.json:25; frontend/package.json:26 | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | React DOM type definitions are development-only tooling dependencies and are declared under devDependencies rather than dependencies. frontend/package.json:20; frontend/package.json:26 |
| BR-6.2 | The build workflow must complete TypeScript checking without emitting compiled TypeScript output before Vite packaging begins. frontend/package.json:8 |

### Process Flow

1. **Install Development Tooling**: The package manager resolves @types/react-dom version 18.3.1 from the declared devDependencies entry for use by local development and build tooling. frontend/package.json:26
2. **Resolve React and React DOM Declarations**: TypeScript tooling resolves the declared React and React DOM type packages while analyzing frontend source that uses React DOM APIs. frontend/package.json:25; frontend/package.json:26
3. **Perform TypeScript Validation**: The build command runs tsc --noEmit and must detect type incompatibilities before application packaging continues. frontend/package.json:8
4. **Package the Frontend**: After TypeScript validation succeeds, the build command runs vite build to package the frontend application. frontend/package.json:8

## 9. TypeScript Compilation Tooling

### Business Requirement

The system shall provide a pinned TypeScript compiler as a development dependency so that frontend source validation can run consistently before the production bundle is produced, reducing the risk of type-invalid frontend changes reaching build output.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall provide the TypeScript compiler as a frontend development dependency, as declared by the "typescript" dependency entry in frontend/package.json:28. | Critical |
| FR-6.2 | The system shall use TypeScript version 5.7.2 rather than an unbounded version range to ensure repeatable compiler behavior, as specified in frontend/package.json:28. | High |
| FR-6.3 | The system shall make the declared TypeScript 5.7.2 compiler available to the frontend build workflow for type validation before bundle generation, using the compiler dependency specified in frontend/package.json:28. | High |
| FR-6.4 | The system shall retain TypeScript as development tooling rather than a runtime application dependency, as its declaration appears in the development dependency configuration in frontend/package.json:28. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | TypeScript compiler version changes must be made explicitly by updating the pinned version declared in frontend/package.json:28. |

### Process Flow

1. **Install Frontend Development Dependencies**: The frontend dependency installation process retrieves the declared TypeScript compiler version 5.7.2 as development tooling.
2. **Run TypeScript Validation**: The frontend build workflow invokes the installed TypeScript compiler with no output emission before Vite produces the application bundle.
3. **Produce Frontend Bundle**: After TypeScript validation completes successfully, the frontend build workflow continues to Vite bundle generation.

## 10. Frontend Unit Test Execution

### Business Requirement

The system shall provide a repeatable frontend unit-test execution capability through Vitest so that frontend behavior can be verified independently of end-to-end browser testing. The frontend package shall declare Vitest as a development dependency and shall expose a test command that runs the configured Vitest test suite.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall provide a `test` package script that executes `vitest run` to run the frontend unit-test suite in non-interactive mode, as declared in frontend/package.json:9. | High |
| FR-6.2 | The system shall declare `vitest` version `2.1.8` as a frontend development dependency so that the `test` script has an available test runner, as declared in frontend/package.json:29. | Critical |
| FR-6.3 | The system shall execute unit tests through the `test` script using Vitest and shall retain browser-based end-to-end testing as the separate `test:e2e` script, as declared in frontend/package.json:9-10. | High |
| FR-6.4 | The system shall make React testing utilities available to frontend unit tests through the declared `@testing-library/react` development dependency, as declared in frontend/package.json:23. | Medium |
| FR-6.5 | The system shall make the `jsdom` development dependency available for frontend tests that require a browser-like DOM environment, as declared in frontend/package.json:26. | Medium |
| FR-6.6 | The system shall make `@testing-library/jest-dom` available as a development dependency for frontend test assertions, as declared in frontend/package.json:22. | Low |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | Frontend unit tests shall be invoked through `vitest run`, which completes the configured test run rather than starting an interactive test process. |
| BR-6.2 | Browser-based end-to-end tests shall remain distinct from the Vitest unit-test workflow. |

### Process Flow

1. **Install test tooling**: The frontend package installation resolves Vitest version 2.1.8 from the development dependencies declared in frontend/package.json:29.
2. **Invoke the unit-test script**: A caller starts frontend unit testing by invoking the `test` package script declared in frontend/package.json:9.
3. **Execute the Vitest run**: The package script runs `vitest run`, causing Vitest to execute the configured frontend unit-test suite and complete the run, as declared in frontend/package.json:9.
4. **Use frontend test support libraries**: Tests may use the declared React testing utilities, DOM assertion extensions, user-event utilities, and jsdom environment dependencies in frontend/package.json:22-26.

## 11. DOM Runtime Dependency Resolution

### Business Requirement

The system shall provide a reproducible browser-like DOM environment for frontend development and automated test dependencies by declaring jsdom as a version-pinned development dependency. This enables the frontend toolchain to resolve the same DOM runtime package during dependency installation without making the package a production runtime dependency.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare jsdom as a frontend development dependency so development and test environments can resolve a browser-like DOM runtime. frontend/package.json:27 | High |
| FR-6.2 | The system shall resolve jsdom version 25.0.1 exactly, ensuring that dependency installation uses the declared DOM runtime release rather than an unspecified version range. frontend/package.json:27 | High |
| FR-6.3 | The system shall keep jsdom in the devDependencies declaration rather than the production dependencies declaration, so the DOM runtime is supplied for frontend development and testing workflows only. frontend/package.json:27 | Medium |
| FR-6.4 | The system shall install the declared jsdom package when frontend development dependencies are installed, allowing test tooling to access the pinned DOM runtime package. frontend/package.json:27 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | The jsdom dependency version shall remain explicitly pinned to 25.0.1 unless the frontend dependency manifest is intentionally updated. |
| BR-6.2 | The DOM runtime package shall remain a development dependency and shall not be treated as an application production dependency. |

### Process Flow

1. **Read Frontend Dependency Manifest**: The frontend package manager reads the development dependency declarations from the frontend package manifest.
2. **Resolve Pinned jsdom Package**: The package manager resolves the jsdom package using the explicitly declared 25.0.1 version.
3. **Install Development DOM Runtime**: The resolved jsdom package is installed with the frontend development dependencies for use by applicable development and test tooling.
4. **Run Tooling With Available DOM Environment**: Frontend tooling that requires a browser-like DOM environment can load the installed jsdom runtime during its execution.

## 12. Browser Test Framework Dependency Resolution

### Business Requirement

The system shall provide a reproducible browser end-to-end testing capability by declaring the Playwright test framework as a development dependency and invoking its locally installed CLI for test execution and Chromium installation. This ensures browser tests use the project-pinned framework version rather than an unspecified globally installed tool (frontend/package.json:10-11, frontend/package.json:21).

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @playwright/test version 1.49.1 as a development dependency so browser test tooling resolves to the project-approved version (frontend/package.json:21). | Critical |
| FR-6.2 | The system shall provide a test:e2e script that invokes the locally installed @playwright/test CLI with the test command to execute browser end-to-end tests (frontend/package.json:10). | Critical |
| FR-6.3 | The system shall provide an install:e2e-browser script that invokes the locally installed @playwright/test CLI to install Chromium for browser test execution (frontend/package.json:11). | High |
| FR-6.4 | The system shall execute browser-test commands through node_modules/@playwright/test/cli.js rather than relying on a globally resolved Playwright executable (frontend/package.json:10-11). | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | Browser end-to-end testing shall use the Playwright test framework version declared in the project development dependencies. |
| BR-6.2 | The supported browser installation workflow shall install Chromium through the provided project script. |

### Process Flow

1. **Resolve Browser Test Dependency**: The package installation process resolves @playwright/test version 1.49.1 from the development dependency declaration (frontend/package.json:21).
2. **Install Chromium**: A user runs install:e2e-browser, and Node executes the local Playwright CLI with the install chromium command (frontend/package.json:11).
3. **Run Browser Tests**: A user runs test:e2e, and Node executes the local Playwright CLI with the test command to run browser end-to-end tests (frontend/package.json:10).

## 13. DOM Matcher Dependency Resolution

### Business Requirement

The system shall declare and resolve @testing-library/jest-dom for the frontend development and test environment so that DOM-specific matcher capabilities are available to supported test tooling without making the package a production runtime dependency. The declared dependency version shall remain explicit to provide reproducible installation behavior and compatible test-environment setup.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @testing-library/jest-dom as a frontend development dependency at version 6.6.3 so that development and test installations can resolve the DOM matcher package. frontend/package.json:22 | High |
| FR-6.2 | The system shall request @testing-library/jest-dom using the exact version string 6.6.3, without a version range prefix, to make the intended package version explicit during dependency resolution. frontend/package.json:22 | High |
| FR-6.3 | The system shall keep @testing-library/jest-dom in devDependencies so that DOM matcher support is provisioned for development and testing rather than declared as a production application dependency. frontend/package.json:22 | Medium |
| FR-6.4 | The system shall make the declared @testing-library/jest-dom package resolvable by the frontend test environment after development dependencies are installed, using the manifest declaration for version 6.6.3. frontend/package.json:22 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | @testing-library/jest-dom shall be maintained as a development dependency at the declared version 6.6.3. |

### Process Flow

1. **Read Frontend Dependency Manifest**: The package manager reads the frontend manifest and identifies @testing-library/jest-dom in the development dependency declarations.
2. **Resolve Declared Matcher Version**: The package manager resolves the explicitly declared @testing-library/jest-dom version 6.6.3 during development dependency installation.
3. **Install Test Environment Dependencies**: The resolved package is installed with the frontend development and test tooling rather than as a production application dependency.
4. **Enable Test-Time Matcher Availability**: The frontend test environment can resolve the installed DOM matcher package when its test configuration or test code requires it.

## 14. React Testing Dependency Resolution

### Business Requirement

The system shall provide the @testing-library/react development dependency at the declared version so that frontend tests can use React-focused testing utilities during the Vitest test workflow without making those utilities part of the production dependency set. This ensures that test tooling is installed and resolved consistently from frontend/package.json:23.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @testing-library/react as a development dependency so that React testing utilities are available to frontend test execution, as specified in frontend/package.json:23. | High |
| FR-6.2 | The system shall resolve @testing-library/react version 16.1.0 for development and test environments, as pinned in frontend/package.json:23. | High |
| FR-6.3 | The system shall retain @testing-library/react in devDependencies rather than dependencies so that the React testing utility is scoped to development and test installation contexts, as shown in frontend/package.json:19-23. | Medium |
| FR-6.4 | The system shall make the declared React testing dependency available when the frontend test command runs Vitest through the test script, as defined in frontend/package.json:8 and declared in frontend/package.json:23. | High |
| FR-6.5 | The system shall resolve the React testing dependency alongside the declared Jest DOM matchers and user-event utilities to support the configured frontend testing toolset, as listed in frontend/package.json:21-24. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | @testing-library/react shall be maintained as a development dependency at version 16.1.0, as declared in frontend/package.json:23. |
| BR-6.2 | Frontend tests shall be executed through the Vitest run command configured in frontend/package.json:8. |

### Process Flow

1. **Read Development Dependencies**: The package manager reads the devDependencies section and identifies @testing-library/react as a required development and test package in frontend/package.json:19-23.
2. **Resolve React Testing Library**: The package manager resolves @testing-library/react at the declared 16.1.0 version from frontend/package.json:23.
3. **Install Supporting Test Tooling**: The development environment installs the declared React testing utility together with Jest DOM, user-event, jsdom, and Vitest entries listed in frontend/package.json:21-28.
4. **Run Frontend Tests**: The test workflow invokes vitest run through the configured test script in frontend/package.json:8, with the resolved development test dependencies available to the test environment.

## 15. User Interaction Testing Dependency Resolution

### Business Requirement

The system shall provide the @testing-library/user-event package as a development dependency so that frontend tests can simulate user interactions without adding this testing capability to the production dependency set. This enables interaction-focused test implementation within the Vitest test workflow while keeping the application runtime dependency set limited to runtime packages.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-6.1 | The system shall declare @testing-library/user-event in the frontend development dependency manifest so development tooling can resolve the user interaction testing library during dependency installation. frontend/package.json:24 | High |
| FR-6.2 | The system shall resolve @testing-library/user-event at version 14.5.2 to provide a defined version baseline for user interaction test behavior. frontend/package.json:24 | High |
| FR-6.3 | The system shall classify @testing-library/user-event as a development dependency rather than a production dependency so user interaction test tooling is not required by the application runtime dependency set. frontend/package.json:20, frontend/package.json:24 | Medium |
| FR-6.4 | The system shall make the declared user interaction testing library available to tests executed through the Vitest run command, allowing the test workflow to use development-resolved testing dependencies. frontend/package.json:9, frontend/package.json:24 | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-6.1 | The @testing-library/user-event package shall remain a development dependency because the manifest places it under devDependencies rather than dependencies. frontend/package.json:20, frontend/package.json:24 |
| BR-6.2 | The user interaction testing dependency shall use the declared 14.5.2 version baseline unless the frontend dependency manifest is intentionally updated. frontend/package.json:24 |

### Process Flow

1. **Resolve Development Test Dependencies**: During frontend dependency installation, the package manager resolves the development dependency declaration for @testing-library/user-event version 14.5.2. frontend/package.json:24
2. **Invoke the Test Runner**: A test execution invokes Vitest through the configured test script, which runs the frontend test suite using installed development tooling. frontend/package.json:9
3. **Use User Interaction Test Support**: Frontend tests may load the resolved @testing-library/user-event development package to model user-driven interactions as part of test execution. frontend/package.json:24

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 5 | contains | frontend_package | frontend_package_devdependencies | frontend/package.json:20 |

# Community 3

This area owns the frontend TypeScript compiler configuration and the source set to which that configuration applies. It establishes language libraries, module behavior, JSX handling, strictness checks, and no-output compilation behavior for frontend sources and the Vite configuration. It also defines the browser iterable APIs available during type checking.

### Slice relationships

```mermaid
flowchart TD
  frontend_tsconfig["tsconfig.json"] -->|contains| frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"]
  frontend_tsconfig["tsconfig.json"] -->|contains| frontend_tsconfig_include["frontend_tsconfig_include"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_allowjs["frontend_tsconfig_compileroptions_allowjs"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_allowsyntheticdefaultimports["frontend_tsconfig_compileroptions_allowsyntheticdefaultimports"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_esmoduleinterop["frontend_tsconfig_compileroptions_esmoduleinterop"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_forceconsistentcasinginfilenames["frontend_tsconfig_compileroptions_forceconsistentcasinginfilenames"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_isolatedmodules["frontend_tsconfig_compileroptions_isolatedmodules"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_jsx["frontend_tsconfig_compileroptions_jsx"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_lib["frontend_tsconfig_compileroptions_lib"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_module["frontend_tsconfig_compileroptions_module"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_moduleresolution["frontend_tsconfig_compileroptions_moduleresolution"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_noemit["frontend_tsconfig_compileroptions_noemit"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_nounusedlocals["frontend_tsconfig_compileroptions_nounusedlocals"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_nounusedparameters["frontend_tsconfig_compileroptions_nounusedparameters"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_resolvejsonmodule["frontend_tsconfig_compileroptions_resolvejsonmodule"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_skiplibcheck["frontend_tsconfig_compileroptions_skiplibcheck"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_strict["frontend_tsconfig_compileroptions_strict"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_target["frontend_tsconfig_compileroptions_target"]
  frontend_tsconfig_compileroptions["frontend_tsconfig_compileroptions"] -->|contains| frontend_tsconfig_compileroptions_usedefineforclassfields["frontend_tsconfig_compileroptions_usedefineforclassfields"]
  frontend_tsconfig_compileroptions_lib["frontend_tsconfig_compileroptions_lib"] -->|extends| ref_dom["ref_dom"]
  frontend_tsconfig_compileroptions_lib["frontend_tsconfig_compileroptions_lib"] -->|extends| ref_dom_iterable["DOM.Iterable"]
  frontend_tsconfig_compileroptions_lib["frontend_tsconfig_compileroptions_lib"] -->|extends| ref_es2020["ref_es2020"]
  frontend_tsconfig_include["frontend_tsconfig_include"] -->|extends| ref_src["ref_src"]
  frontend_tsconfig_include["frontend_tsconfig_include"] -->|extends| ref_vite_config_ts["vite.config.ts"]
```

### Area flow

```mermaid
flowchart TD
  frontend_tsconfig --> ref_dom_iterable
  frontend_tsconfig --> ref_vite_config_ts
```

## 1. Frontend TypeScript Compilation Policy

### Business Requirement

The system shall enforce a consistent frontend TypeScript compilation policy so that source code is type-checked against the intended browser and ECMAScript environment, resolves modules in alignment with the bundler, validates React JSX syntax, and produces diagnostics without generating compilation output. This policy shall apply to the frontend source directory and Vite configuration to detect integration and type-safety issues before build tooling proceeds.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-3.1 | The system shall enable strict TypeScript type checking for frontend compilation to require sound nullability, assignment, and type-inference validation as configured by "strict": true in frontend/tsconfig.json:10. | Critical |
| FR-3.2 | The system shall type-check frontend code against the ES2020 target and the DOM, DOM.Iterable, and ES2020 library definitions as configured in frontend/tsconfig.json:3 and frontend/tsconfig.json:5. | High |
| FR-3.3 | The system shall use ESNext modules and Bundler module resolution so that TypeScript resolves frontend imports consistently with the build environment, as configured in frontend/tsconfig.json:12 and frontend/tsconfig.json:13. | High |
| FR-3.4 | The system shall validate JSX using the react-jsx transform setting for frontend React source files, as configured by "jsx": "react-jsx" in frontend/tsconfig.json:17. | High |
| FR-3.5 | The system shall include the src directory and vite.config.ts in TypeScript compilation and shall not accept JavaScript source files, as configured by "include": ["src", "vite.config.ts"] in frontend/tsconfig.json:21 and "allowJs": false in frontend/tsconfig.json:6. | Medium |
| FR-3.6 | The system shall perform TypeScript validation without emitting compiled files, as configured by "noEmit": true in frontend/tsconfig.json:16. | High |
| FR-3.7 | The system shall support ECMAScript module interoperability, allow synthetic default imports, and enforce consistent file-name casing to prevent environment-dependent import behavior, as configured in frontend/tsconfig.json:8, frontend/tsconfig.json:9, and frontend/tsconfig.json:11. | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-3.1 | Frontend TypeScript validation shall be diagnostic-only and shall not generate emitted JavaScript or declaration artifacts. |
| BR-3.2 | Unused local variables and unused parameters shall not independently fail TypeScript compilation. |

### Process Flow

1. **Load Frontend Compilation Settings**: The TypeScript compiler loads the frontend configuration and applies the ES2020 target, browser library definitions, strict checking, module settings, and JSX policy.
2. **Select Included Source Files**: The compiler evaluates the configured include entries and validates TypeScript sources under src together with vite.config.ts while excluding JavaScript files from compilation.
3. **Resolve and Type-Check Imports**: The compiler resolves ESNext imports using Bundler module resolution, accepts configured interoperability behavior, enforces consistent path casing, and type-checks modules in isolation.
4. **Report Diagnostics Without Emission**: The compiler reports applicable TypeScript diagnostics, including strict type errors and JSX validation errors, while producing no output files because noEmit is enabled.

## 2. Browser Iterable API Type Availability

### Business Requirement

The system shall configure frontend TypeScript compilation with browser DOM, browser iterable API, and ES2020 type libraries so that frontend source can safely type-check browser collections and modern JavaScript APIs without requiring locally declared substitutes. This preserves consistent compile-time availability of iterable browser interfaces for the configured frontend sources.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-3.1 | The system shall include the DOM type library in the frontend compiler library configuration so that standard browser API declarations are available during type checking. frontend/tsconfig.json:5 | High |
| FR-3.2 | The system shall include the DOM.Iterable type library so that iterable browser interfaces and collection APIs are recognized during frontend TypeScript type checking. frontend/tsconfig.json:5 | Critical |
| FR-3.3 | The system shall include the ES2020 type library alongside browser libraries so that frontend compilation has declarations for the configured modern JavaScript language level. frontend/tsconfig.json:5 | High |
| FR-3.4 | The system shall apply the configured DOM, DOM.Iterable, and ES2020 libraries when type-checking source files included from the src directory and the Vite configuration file. frontend/tsconfig.json:5; frontend/tsconfig.json:19 | High |
| FR-3.5 | The system shall perform frontend type validation without emitting compiled output from this TypeScript configuration. frontend/tsconfig.json:16 | Medium |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-3.1 | Browser API declarations shall be supplied through the configured DOM and DOM.Iterable libraries. |
| BR-3.2 | Modern JavaScript declarations shall be supplied through the ES2020 library configuration. |

### Process Flow

1. **Load Frontend Compiler Settings**: The TypeScript compiler loads the frontend compiler options, including the configured library list in frontend/tsconfig.json:5.
2. **Resolve Browser and Language Declarations**: The compiler resolves DOM, DOM.Iterable, and ES2020 declarations so browser iterable APIs and ES2020 APIs can be type-checked. frontend/tsconfig.json:5
3. **Type-Check Included Frontend Files**: The compiler applies the configured declarations while processing files included from src and vite.config.ts. frontend/tsconfig.json:19
4. **Complete Validation Without Emission**: The compiler completes validation without producing emitted output under this configuration. frontend/tsconfig.json:16

## 3. Vite Configuration Type-Checking Coverage

### Business Requirement

The system shall type-check the Vite configuration together with application source so that build-tool configuration defects are detected under the same TypeScript policy as frontend code before generated JavaScript is produced. This coverage shall include the configured Vite file explicitly and shall preserve strict compiler behavior for reliable development and build validation.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-3.1 | The system shall include `vite.config.ts` in the TypeScript compilation input so that Vite configuration is checked alongside application source. frontend/tsconfig.json:21 | Critical |
| FR-3.2 | The system shall include the `src` directory in the TypeScript compilation input to validate frontend source under the configured compiler policy. frontend/tsconfig.json:21 | High |
| FR-3.3 | The system shall enable TypeScript strict mode when checking included frontend source and Vite configuration. frontend/tsconfig.json:10 | Critical |
| FR-3.4 | The system shall resolve modules using the `Bundler` resolution strategy when type-checking included files. frontend/tsconfig.json:13 | High |
| FR-3.5 | The system shall permit JSON module resolution during type checking of included source and configuration files. frontend/tsconfig.json:14 | Medium |
| FR-3.6 | The system shall perform type checking without emitting compiled output files. frontend/tsconfig.json:16 | High |

### Non-Functional Requirements

| Category | Constraint | Source |
|:---|:---|:---|
| Build Output Control | Type checking shall emit zero compiled output files because `noEmit` is enabled. | frontend/tsconfig.json:16 |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-3.1 | Vite configuration shall be explicitly included in compiler input rather than relying solely on source-directory inclusion. |
| BR-3.2 | Type checking shall use strict TypeScript semantics for all included files. |

### Process Flow

1. **Load Compiler Configuration**: The TypeScript compiler loads the configured compiler options and input inclusion rules from the frontend TypeScript configuration.
2. **Select Application and Vite Inputs**: The compiler selects files under `src` and explicitly selects `vite.config.ts` for checking.
3. **Resolve and Validate Types**: The compiler resolves imports using bundler-style module resolution, supports JSON module imports, and validates the selected files in strict mode.
4. **Complete Without Output**: The compiler reports type-checking results without generating compiled JavaScript or other emitted output.

# Community 7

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

# Community 1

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

# Community 4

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

# Community 10

This area owns initialization of the catalog repository with an asynchronous database session. The system shall establish the repository dependency required for catalog data operations and integration with the repository area documented in Community 0.

### Slice relationships

```mermaid
flowchart TD
  backend_app_repositories_catalog_repository_catalogrepository_init[".__init__#40;#41;"] -->|references| backend_app_repositories_catalog_repository_py_asyncsession["backend_app_repositories_catalog_repository_py_asyncsession"]
  backend_app_repositories_catalog_repository_catalogrepository_init[".__init__#40;#41;"] -->|rationale_for| backend_app_repositories_catalog_repository_rationale_15["backend_app_repositories_catalog_repository_rationale_15"]
```

## 1. Catalog Repository Session Initialization

### Business Requirement

The system shall initialize each catalog repository with the active asynchronous, request-scoped database session so that published-title retrieval operations execute through the caller-provided persistence context and consistently apply catalog publication rules (backend/app/repositories/catalog_repository.py:14-20).

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-10.1 | The system shall require an AsyncSession when constructing the catalog repository so that catalog persistence operations use asynchronous database access (backend/app/repositories/catalog_repository.py:14). | Critical |
| FR-10.2 | The system shall retain the supplied request-scoped session in the repository private session attribute for subsequent catalog queries (backend/app/repositories/catalog_repository.py:20). | Critical |
| FR-10.3 | The system shall use the initialized session to calculate the total number of published titles and retrieve an ordered, paginated published-title result set (backend/app/repositories/catalog_repository.py:29-33). | High |
| FR-10.4 | The system shall use the initialized session to retrieve a title only when its identifier matches and the title is marked as published (backend/app/repositories/catalog_repository.py:44-46). | High |

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-10.1 | Only titles marked as published are eligible for catalog listing and individual retrieval (backend/app/repositories/catalog_repository.py:28-32, backend/app/repositories/catalog_repository.py:44-46). |
| BR-10.2 | An invalid public title UUID string shall produce no catalog title result rather than a database lookup (backend/app/repositories/catalog_repository.py:40-42). |

### Process Flow

1. **Receive Repository Session**: A caller constructs the catalog repository and supplies the active asynchronous database session (backend/app/repositories/catalog_repository.py:14-18).
2. **Store Session Context**: The repository stores the supplied session as its private persistence context (backend/app/repositories/catalog_repository.py:20).
3. **Execute Published Catalog Queries**: Catalog retrieval methods use the stored session to query published titles for stable pages or individual title lookup (backend/app/repositories/catalog_repository.py:29-33, backend/app/repositories/catalog_repository.py:44-46).

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 0 | method | backend_app_repositories_catalog_repository_catalogrepository | backend_app_repositories_catalog_repository_catalogrepository_init | backend/app/repositories/catalog_repository.py:14 |

# Community 11

This area owns asynchronous retrieval of catalog titles by title identifier. The system provides a catalog-title lookup that can return a matching title or no result when no title is available.

### Slice relationships

```mermaid
flowchart TD
  backend_app_services_catalog_service_catalogservice_get_title[".get_title#40;#41;"] -->|references| backend_app_services_catalog_service_py_catalogtitle["backend_app_services_catalog_service_py_catalogtitle"]
  backend_app_services_catalog_service_catalogservice_get_title[".get_title#40;#41;"] -->|rationale_for| backend_app_services_catalog_service_rationale_31["backend_app_services_catalog_service_rationale_31"]
```

## 1. Catalog Title Lookup

### Business Requirement

The system shall retrieve catalog metadata for a requested public title identifier only when that title is published, so that consumers receive public catalog information without exposing unavailable or unpublished titles.

### Functional Requirements

| ID | Requirement | Priority |
|:---|:---|:---|
| FR-11.1 | The system shall accept a public title UUID string as the lookup identifier when retrieving a catalog title. Cite backend/app/services/catalog_service.py:30. | High |
| FR-11.2 | The system shall request title data through the repository's published-title lookup operation, ensuring that the lookup is limited to published titles. Cite backend/app/services/catalog_service.py:36. | Critical |
| FR-11.3 | The system shall validate a retrieved title against the CatalogTitle schema before returning it to the caller. Cite backend/app/services/catalog_service.py:37. | High |
| FR-11.4 | The system shall return no result when the published-title repository lookup does not return a title. Cite backend/app/services/catalog_service.py:37. | High |

### Data Contract Examples

**Catalog Title Lookup Result:**

```python
CatalogTitle | None
```

### Business Rules

| Rule ID | Description |
|:---|:---|
| BR-11.1 | Only published catalog titles are eligible for retrieval. |
| BR-11.2 | A title that is unavailable from the published-title lookup shall be represented as no result rather than as catalog metadata. |

### Process Flow

1. **Receive Title Identifier**: The service receives the public title UUID string supplied for the catalog title lookup.
2. **Look Up Published Title**: The service awaits the repository published-title lookup using the supplied identifier.
3. **Validate Retrieved Metadata**: When the repository returns a title, the service validates the title as a CatalogTitle model.
4. **Return Lookup Result**: The service returns the validated CatalogTitle when available; otherwise, it returns no result.

## Related topics

| Other topic | Relation | This symbol | Other symbol | Path |
|:---|:---|:---|:---|:---|
| Community 0 | method | backend_app_services_catalog_service_catalogservice | backend_app_services_catalog_service_catalogservice_get_title | backend/app/services/catalog_service.py:30 |

# Community 12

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

# Community 9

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

# Community 8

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

# Community 0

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

# Community 2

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

# Appendix A — Topic index

| Topic | File | Subtopics |
|:---|:---|:---|
| [External dependencies](#external-dependencies) | [topic_external.md](topic_external.md) | 6 |
| [Community 5](#community-5) | [topic_5.md](topic_5.md) | 1 |
| [Community 6](#community-6) | [topic_6.md](topic_6.md) | 15 |
| [Community 3](#community-3) | [topic_3.md](topic_3.md) | 3 |
| [Community 7](#community-7) | [topic_7.md](topic_7.md) | 6 |
| [Community 1](#community-1) | [topic_1.md](topic_1.md) | 12 |
| [Community 4](#community-4) | [topic_4.md](topic_4.md) | 8 |
| [Community 10](#community-10) | [topic_10.md](topic_10.md) | 1 |
| [Community 11](#community-11) | [topic_11.md](topic_11.md) | 1 |
| [Community 12](#community-12) | [topic_12.md](topic_12.md) | 1 |
| [Community 9](#community-9) | [topic_9.md](topic_9.md) | 4 |
| [Community 8](#community-8) | [topic_8.md](topic_8.md) | 5 |
| [Community 0](#community-0) | [topic_0.md](topic_0.md) | 15 |
| [Community 2](#community-2) | [topic_2.md](topic_2.md) | 15 |

# Appendix B — Requirement ID index

| ID | Topic | Section | Priority |
|:---|:---|:---|:---|
| FR-1.1 | External dependencies | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) | High |
| FR-1.2 | External dependencies | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) | Medium |
| FR-1.3 | External dependencies | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) | High |
| FR-1.4 | External dependencies | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) | Medium |
| BR-1.1 | External dependencies | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) |  |
| FR-1.1 | External dependencies | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) | High |
| FR-1.2 | External dependencies | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) | High |
| FR-1.3 | External dependencies | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) | High |
| FR-1.4 | External dependencies | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) | Medium |
| BR-1.1 | External dependencies | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) |  |
| FR-1.1 | External dependencies | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) | High |
| FR-1.2 | External dependencies | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) | High |
| FR-1.3 | External dependencies | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) | Critical |
| FR-1.4 | External dependencies | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) | Critical |
| BR-1.1 | External dependencies | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) |  |
| FR-1.1 | External dependencies | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) | Critical |
| FR-1.2 | External dependencies | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) | High |
| FR-1.3 | External dependencies | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) | High |
| FR-1.4 | External dependencies | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) | Medium |
| BR-1.1 | External dependencies | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) |  |
| FR-1.1 | External dependencies | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) | High |
| FR-1.2 | External dependencies | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) | High |
| FR-1.3 | External dependencies | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) | Critical |
| FR-1.4 | External dependencies | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) | Critical |
| FR-1.5 | External dependencies | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) | High |
| FR-1.6 | External dependencies | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) | Medium |
| BR-1.1 | External dependencies | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |  |
| BR-1.2 | External dependencies | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |  |
| FR-1.1 | External dependencies | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) | High |
| FR-1.2 | External dependencies | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) | Critical |
| FR-1.3 | External dependencies | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) | High |
| FR-1.4 | External dependencies | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) | High |
| FR-1.5 | External dependencies | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) | Critical |
| BR-1.1 | External dependencies | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |  |
| BR-1.2 | External dependencies | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |  |
| FR-5.1 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) | High |
| FR-5.2 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) | Critical |
| FR-5.3 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) | High |
| FR-5.4 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) | High |
| FR-5.5 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) | Medium |
| FR-5.6 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) | High |
| FR-5.7 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) | High |
| BR-5.1 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |  |
| BR-5.2 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |  |
| FR-6.1 | Community 6 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) | High |
| FR-6.2 | Community 6 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) | High |
| FR-6.3 | Community 6 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) | High |
| FR-6.4 | Community 6 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) | High |
| FR-6.5 | Community 6 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) | Critical |
| FR-6.6 | Community 6 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) | Medium |
| BR-6.1 | Community 6 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |  |
| BR-6.2 | Community 6 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |  |
| FR-6.1 | Community 6 | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) | High |
| FR-6.2 | Community 6 | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) | High |
| FR-6.3 | Community 6 | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) | High |
| FR-6.4 | Community 6 | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) | Medium |
| FR-6.5 | Community 6 | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) | Medium |
| BR-6.1 | Community 6 | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |  |
| BR-6.2 | Community 6 | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |  |
| FR-6.1 | Community 6 | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) | Critical |
| FR-6.2 | Community 6 | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) | Critical |
| FR-6.3 | Community 6 | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) | High |
| FR-6.4 | Community 6 | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) | High |
| BR-6.1 | Community 6 | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |  |
| BR-6.2 | Community 6 | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |  |
| FR-6.1 | Community 6 | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) | High |
| FR-6.2 | Community 6 | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) | High |
| FR-6.3 | Community 6 | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) | Medium |
| FR-6.4 | Community 6 | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) | High |
| BR-6.1 | Community 6 | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) |  |
| FR-6.1 | Community 6 | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) | High |
| FR-6.2 | Community 6 | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) | High |
| FR-6.3 | Community 6 | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) | Medium |
| FR-6.4 | Community 6 | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) | High |
| BR-6.1 | Community 6 | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) |  |
| FR-6.1 | Community 6 | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) | High |
| FR-6.2 | Community 6 | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) | High |
| FR-6.3 | Community 6 | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) | Medium |
| FR-6.4 | Community 6 | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) | Medium |
| BR-6.1 | Community 6 | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) |  |
| FR-6.1 | Community 6 | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) | High |
| FR-6.2 | Community 6 | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) | High |
| FR-6.3 | Community 6 | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) | High |
| FR-6.4 | Community 6 | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) | Medium |
| FR-6.5 | Community 6 | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) | Medium |
| BR-6.1 | Community 6 | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |  |
| BR-6.2 | Community 6 | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |  |
| FR-6.1 | Community 6 | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) | High |
| FR-6.2 | Community 6 | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) | High |
| FR-6.3 | Community 6 | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) | High |
| FR-6.4 | Community 6 | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) | Critical |
| FR-6.5 | Community 6 | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) | Medium |
| BR-6.1 | Community 6 | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |  |
| BR-6.2 | Community 6 | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |  |
| FR-6.1 | Community 6 | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) | Critical |
| FR-6.2 | Community 6 | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) | High |
| FR-6.3 | Community 6 | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) | High |
| FR-6.4 | Community 6 | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) | Medium |
| BR-6.1 | Community 6 | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) |  |
| FR-6.1 | Community 6 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) | High |
| FR-6.2 | Community 6 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) | Critical |
| FR-6.3 | Community 6 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) | High |
| FR-6.4 | Community 6 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) | Medium |
| FR-6.5 | Community 6 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) | Medium |
| FR-6.6 | Community 6 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) | Low |
| BR-6.1 | Community 6 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |  |
| BR-6.2 | Community 6 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |  |
| FR-6.1 | Community 6 | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) | High |
| FR-6.2 | Community 6 | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) | High |
| FR-6.3 | Community 6 | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) | Medium |
| FR-6.4 | Community 6 | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) | High |
| BR-6.1 | Community 6 | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |  |
| BR-6.2 | Community 6 | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |  |
| FR-6.1 | Community 6 | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) | Critical |
| FR-6.2 | Community 6 | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) | Critical |
| FR-6.3 | Community 6 | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) | High |
| FR-6.4 | Community 6 | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) | High |
| BR-6.1 | Community 6 | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |  |
| BR-6.2 | Community 6 | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |  |
| FR-6.1 | Community 6 | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) | High |
| FR-6.2 | Community 6 | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) | High |
| FR-6.3 | Community 6 | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) | Medium |
| FR-6.4 | Community 6 | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) | High |
| BR-6.1 | Community 6 | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) |  |
| FR-6.1 | Community 6 | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) | High |
| FR-6.2 | Community 6 | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) | High |
| FR-6.3 | Community 6 | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) | Medium |
| FR-6.4 | Community 6 | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) | High |
| FR-6.5 | Community 6 | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) | Medium |
| BR-6.1 | Community 6 | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |  |
| BR-6.2 | Community 6 | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |  |
| FR-6.1 | Community 6 | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) | High |
| FR-6.2 | Community 6 | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) | High |
| FR-6.3 | Community 6 | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) | Medium |
| FR-6.4 | Community 6 | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) | High |
| BR-6.1 | Community 6 | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |  |
| BR-6.2 | Community 6 | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |  |
| FR-3.1 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) | Critical |
| FR-3.2 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) | High |
| FR-3.3 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) | High |
| FR-3.4 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) | High |
| FR-3.5 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) | Medium |
| FR-3.6 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) | High |
| FR-3.7 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) | Medium |
| BR-3.1 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |  |
| BR-3.2 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |  |
| FR-3.1 | Community 3 | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) | High |
| FR-3.2 | Community 3 | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) | Critical |
| FR-3.3 | Community 3 | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) | High |
| FR-3.4 | Community 3 | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) | High |
| FR-3.5 | Community 3 | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) | Medium |
| BR-3.1 | Community 3 | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |  |
| BR-3.2 | Community 3 | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |  |
| FR-3.1 | Community 3 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) | Critical |
| FR-3.2 | Community 3 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) | High |
| FR-3.3 | Community 3 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) | Critical |
| FR-3.4 | Community 3 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) | High |
| FR-3.5 | Community 3 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) | Medium |
| FR-3.6 | Community 3 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) | High |
| BR-3.1 | Community 3 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |  |
| BR-3.2 | Community 3 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |  |
| FR-7.1 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) | Critical |
| FR-7.2 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) | High |
| FR-7.3 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) | Critical |
| FR-7.4 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) | High |
| FR-7.5 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) | High |
| FR-7.6 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) | Medium |
| BR-7.1 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |  |
| BR-7.2 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |  |
| BR-7.3 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |  |
| FR-7.1 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) | Critical |
| FR-7.2 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) | High |
| FR-7.3 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) | Critical |
| FR-7.4 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) | High |
| FR-7.5 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) | High |
| FR-7.6 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) | High |
| BR-7.1 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) |  |
| BR-7.2 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) |  |
| BR-7.3 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) |  |
| FR-7.1 | Community 7 | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) | Critical |
| FR-7.2 | Community 7 | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) | Critical |
| FR-7.3 | Community 7 | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) | High |
| FR-7.4 | Community 7 | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) | High |
| FR-7.5 | Community 7 | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) | Medium |
| BR-7.1 | Community 7 | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |  |
| BR-7.2 | Community 7 | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |  |
| FR-7.1 | Community 7 | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) | Critical |
| FR-7.2 | Community 7 | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) | Critical |
| FR-7.3 | Community 7 | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) | High |
| FR-7.4 | Community 7 | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) | Critical |
| FR-7.5 | Community 7 | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) | High |
| BR-7.1 | Community 7 | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |  |
| BR-7.2 | Community 7 | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |  |
| FR-7.1 | Community 7 | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) | High |
| FR-7.2 | Community 7 | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) | Critical |
| FR-7.3 | Community 7 | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) | High |
| FR-7.4 | Community 7 | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) | Medium |
| BR-7.1 | Community 7 | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) |  |
| FR-7.1 | Community 7 | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) | High |
| FR-7.2 | Community 7 | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) | High |
| FR-7.3 | Community 7 | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) | High |
| FR-7.4 | Community 7 | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) | Critical |
| FR-7.5 | Community 7 | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) | Medium |
| BR-7.1 | Community 7 | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |  |
| BR-7.2 | Community 7 | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |  |
| FR-1.1 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) | Critical |
| FR-1.2 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) | High |
| FR-1.3 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) | High |
| FR-1.4 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) | High |
| FR-1.5 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) | Medium |
| FR-1.6 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) | Critical |
| BR-1.1 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |  |
| BR-1.2 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |  |
| BR-1.3 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |  |
| FR-1.1 | Community 1 | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) | High |
| FR-1.2 | Community 1 | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) | High |
| FR-1.3 | Community 1 | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) | Critical |
| FR-1.4 | Community 1 | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) | Critical |
| FR-1.5 | Community 1 | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) | High |
| BR-1.1 | Community 1 | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |  |
| BR-1.2 | Community 1 | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |  |
| FR-1.1 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) | Critical |
| FR-1.2 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) | Critical |
| FR-1.3 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) | High |
| FR-1.4 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) | High |
| FR-1.5 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) | Medium |
| FR-1.6 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) | Critical |
| BR-1.1 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |  |
| BR-1.2 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |  |
| BR-1.3 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |  |
| FR-1.1 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) | Critical |
| FR-1.2 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) | High |
| FR-1.3 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) | Critical |
| FR-1.4 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) | Critical |
| FR-1.5 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) | High |
| FR-1.6 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) | High |
| FR-1.7 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) | High |
| BR-1.1 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |  |
| BR-1.2 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |  |
| FR-1.1 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) | High |
| FR-1.2 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) | High |
| FR-1.3 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) | High |
| FR-1.4 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) | Critical |
| FR-1.5 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) | High |
| FR-1.6 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) | Critical |
| FR-1.7 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) | High |
| BR-1.1 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |  |
| BR-1.2 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |  |
| BR-1.3 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |  |
| FR-1.1 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) | Critical |
| FR-1.2 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) | Critical |
| FR-1.3 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) | High |
| FR-1.4 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) | High |
| FR-1.5 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) | Critical |
| FR-1.6 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) | High |
| FR-1.7 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) | High |
| BR-1.1 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |  |
| BR-1.2 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |  |
| FR-1.1 | Community 1 | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) | High |
| FR-1.2 | Community 1 | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) | High |
| FR-1.3 | Community 1 | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) | High |
| FR-1.4 | Community 1 | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) | Medium |
| BR-1.1 | Community 1 | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |  |
| BR-1.2 | Community 1 | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |  |
| FR-1.1 | Community 1 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) | High |
| FR-1.2 | Community 1 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) | High |
| FR-1.3 | Community 1 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) | Critical |
| FR-1.4 | Community 1 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) | High |
| FR-1.5 | Community 1 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) | Critical |
| FR-1.6 | Community 1 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) | High |
| BR-1.1 | Community 1 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |  |
| BR-1.2 | Community 1 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |  |
| FR-1.1 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) | Critical |
| FR-1.2 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) | High |
| FR-1.3 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) | High |
| FR-1.4 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) | Critical |
| FR-1.5 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) | Critical |
| FR-1.6 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) | High |
| BR-1.1 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |  |
| BR-1.2 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |  |
| BR-1.3 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |  |
| FR-1.1 | Community 1 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) | Critical |
| FR-1.2 | Community 1 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) | Critical |
| FR-1.3 | Community 1 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) | High |
| FR-1.4 | Community 1 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) | Critical |
| FR-1.5 | Community 1 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) | High |
| FR-1.6 | Community 1 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) | High |
| BR-1.1 | Community 1 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |  |
| BR-1.2 | Community 1 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |  |
| FR-1.1 | Community 1 | [11. Published Title Lookup](#11-published-title-lookup) | High |
| FR-1.2 | Community 1 | [11. Published Title Lookup](#11-published-title-lookup) | Critical |
| FR-1.3 | Community 1 | [11. Published Title Lookup](#11-published-title-lookup) | High |
| FR-1.4 | Community 1 | [11. Published Title Lookup](#11-published-title-lookup) | Critical |
| FR-1.5 | Community 1 | [11. Published Title Lookup](#11-published-title-lookup) | Critical |
| FR-1.6 | Community 1 | [11. Published Title Lookup](#11-published-title-lookup) | High |
| BR-1.1 | Community 1 | [11. Published Title Lookup](#11-published-title-lookup) |  |
| BR-1.2 | Community 1 | [11. Published Title Lookup](#11-published-title-lookup) |  |
| FR-1.1 | Community 1 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) | Critical |
| FR-1.2 | Community 1 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) | High |
| FR-1.3 | Community 1 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) | High |
| FR-1.4 | Community 1 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) | High |
| FR-1.5 | Community 1 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) | Medium |
| FR-1.6 | Community 1 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) | High |
| BR-1.1 | Community 1 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |  |
| BR-1.2 | Community 1 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |  |
| FR-4.1 | Community 4 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) | High |
| FR-4.2 | Community 4 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) | Critical |
| FR-4.3 | Community 4 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) | Critical |
| FR-4.4 | Community 4 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) | High |
| FR-4.5 | Community 4 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) | High |
| FR-4.6 | Community 4 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) | High |
| BR-4.1 | Community 4 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |  |
| BR-4.2 | Community 4 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |  |
| FR-4.1 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) | Critical |
| FR-4.2 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) | High |
| FR-4.3 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) | Critical |
| FR-4.4 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) | Critical |
| FR-4.5 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) | High |
| FR-4.6 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) | High |
| FR-4.7 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) | High |
| BR-4.1 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |  |
| BR-4.2 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |  |
| FR-4.1 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) | Critical |
| FR-4.2 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) | Critical |
| FR-4.3 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) | High |
| FR-4.4 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) | High |
| FR-4.5 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) | Critical |
| FR-4.6 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) | High |
| FR-4.7 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) | Critical |
| FR-4.8 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) | High |
| BR-4.1 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |  |
| BR-4.2 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |  |
| BR-4.3 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |  |
| FR-4.1 | Community 4 | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) | High |
| FR-4.2 | Community 4 | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) | Critical |
| FR-4.3 | Community 4 | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) | Critical |
| FR-4.4 | Community 4 | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) | Critical |
| FR-4.5 | Community 4 | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) | High |
| BR-4.1 | Community 4 | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |  |
| BR-4.2 | Community 4 | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |  |
| FR-4.1 | Community 4 | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) | Critical |
| FR-4.2 | Community 4 | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) | High |
| FR-4.3 | Community 4 | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) | High |
| FR-4.4 | Community 4 | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) | Critical |
| FR-4.5 | Community 4 | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) | High |
| BR-4.1 | Community 4 | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |  |
| BR-4.2 | Community 4 | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |  |
| FR-4.1 | Community 4 | [6. Development Schema Creation](#6-development-schema-creation) | Critical |
| FR-4.2 | Community 4 | [6. Development Schema Creation](#6-development-schema-creation) | Critical |
| FR-4.3 | Community 4 | [6. Development Schema Creation](#6-development-schema-creation) | High |
| FR-4.4 | Community 4 | [6. Development Schema Creation](#6-development-schema-creation) | High |
| BR-4.1 | Community 4 | [6. Development Schema Creation](#6-development-schema-creation) |  |
| BR-4.2 | Community 4 | [6. Development Schema Creation](#6-development-schema-creation) |  |
| FR-4.1 | Community 4 | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) | Critical |
| FR-4.2 | Community 4 | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) | Critical |
| FR-4.3 | Community 4 | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) | High |
| FR-4.4 | Community 4 | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) | Medium |
| BR-4.1 | Community 4 | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) |  |
| FR-4.1 | Community 4 | [8. Service Health Status Reporting](#8-service-health-status-reporting) | Critical |
| FR-4.2 | Community 4 | [8. Service Health Status Reporting](#8-service-health-status-reporting) | Critical |
| FR-4.3 | Community 4 | [8. Service Health Status Reporting](#8-service-health-status-reporting) | High |
| FR-4.4 | Community 4 | [8. Service Health Status Reporting](#8-service-health-status-reporting) | High |
| FR-4.5 | Community 4 | [8. Service Health Status Reporting](#8-service-health-status-reporting) | Medium |
| BR-4.1 | Community 4 | [8. Service Health Status Reporting](#8-service-health-status-reporting) |  |
| FR-10.1 | Community 10 | [1. Catalog Repository Session Initialization](#1-catalog-repository-session-initialization) | Critical |
| FR-10.2 | Community 10 | [1. Catalog Repository Session Initialization](#1-catalog-repository-session-initialization) | Critical |
| FR-10.3 | Community 10 | [1. Catalog Repository Session Initialization](#1-catalog-repository-session-initialization) | High |
| FR-10.4 | Community 10 | [1. Catalog Repository Session Initialization](#1-catalog-repository-session-initialization) | High |
| BR-10.1 | Community 10 | [1. Catalog Repository Session Initialization](#1-catalog-repository-session-initialization) |  |
| BR-10.2 | Community 10 | [1. Catalog Repository Session Initialization](#1-catalog-repository-session-initialization) |  |
| FR-11.1 | Community 11 | [1. Catalog Title Lookup](#1-catalog-title-lookup) | High |
| FR-11.2 | Community 11 | [1. Catalog Title Lookup](#1-catalog-title-lookup) | Critical |
| FR-11.3 | Community 11 | [1. Catalog Title Lookup](#1-catalog-title-lookup) | High |
| FR-11.4 | Community 11 | [1. Catalog Title Lookup](#1-catalog-title-lookup) | High |
| BR-11.1 | Community 11 | [1. Catalog Title Lookup](#1-catalog-title-lookup) |  |
| BR-11.2 | Community 11 | [1. Catalog Title Lookup](#1-catalog-title-lookup) |  |
| FR-12.1 | Community 12 | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) | High |
| FR-12.2 | Community 12 | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) | Critical |
| FR-12.3 | Community 12 | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) | High |
| FR-12.4 | Community 12 | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) | High |
| FR-12.5 | Community 12 | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) | High |
| BR-12.1 | Community 12 | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |  |
| BR-12.2 | Community 12 | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |  |
| FR-9.1 | Community 9 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) | Critical |
| FR-9.2 | Community 9 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) | High |
| FR-9.3 | Community 9 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) | High |
| FR-9.4 | Community 9 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) | High |
| FR-9.5 | Community 9 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) | High |
| FR-9.6 | Community 9 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) | Critical |
| BR-9.1 | Community 9 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |  |
| BR-9.2 | Community 9 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |  |
| FR-9.1 | Community 9 | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) | Critical |
| FR-9.2 | Community 9 | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) | High |
| FR-9.3 | Community 9 | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) | High |
| FR-9.4 | Community 9 | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) | High |
| FR-9.5 | Community 9 | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) | Medium |
| BR-9.1 | Community 9 | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |  |
| BR-9.2 | Community 9 | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |  |
| FR-9.1 | Community 9 | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) | Critical |
| FR-9.2 | Community 9 | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) | Critical |
| FR-9.3 | Community 9 | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) | High |
| FR-9.4 | Community 9 | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) | Medium |
| FR-9.5 | Community 9 | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) | High |
| BR-9.1 | Community 9 | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |  |
| BR-9.2 | Community 9 | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |  |
| FR-9.1 | Community 9 | [4. Public Schema Package Exports](#4-public-schema-package-exports) | High |
| FR-9.2 | Community 9 | [4. Public Schema Package Exports](#4-public-schema-package-exports) | High |
| FR-9.3 | Community 9 | [4. Public Schema Package Exports](#4-public-schema-package-exports) | High |
| FR-9.4 | Community 9 | [4. Public Schema Package Exports](#4-public-schema-package-exports) | Medium |
| BR-9.1 | Community 9 | [4. Public Schema Package Exports](#4-public-schema-package-exports) |  |
| BR-9.2 | Community 9 | [4. Public Schema Package Exports](#4-public-schema-package-exports) |  |
| FR-8.1 | Community 8 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) | Critical |
| FR-8.2 | Community 8 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) | High |
| FR-8.3 | Community 8 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) | High |
| FR-8.4 | Community 8 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) | High |
| FR-8.5 | Community 8 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) | High |
| BR-8.1 | Community 8 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |  |
| BR-8.2 | Community 8 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |  |
| BR-8.3 | Community 8 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |  |
| FR-8.1 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) | Critical |
| FR-8.2 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) | Critical |
| FR-8.3 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) | Critical |
| FR-8.4 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) | High |
| FR-8.5 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) | High |
| FR-8.6 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) | High |
| FR-8.7 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) | High |
| BR-8.1 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |  |
| BR-8.2 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |  |
| FR-8.1 | Community 8 | [3. Pagination Bound Validation](#3-pagination-bound-validation) | High |
| FR-8.2 | Community 8 | [3. Pagination Bound Validation](#3-pagination-bound-validation) | High |
| FR-8.3 | Community 8 | [3. Pagination Bound Validation](#3-pagination-bound-validation) | High |
| FR-8.4 | Community 8 | [3. Pagination Bound Validation](#3-pagination-bound-validation) | High |
| BR-8.1 | Community 8 | [3. Pagination Bound Validation](#3-pagination-bound-validation) |  |
| BR-8.2 | Community 8 | [3. Pagination Bound Validation](#3-pagination-bound-validation) |  |
| BR-8.3 | Community 8 | [3. Pagination Bound Validation](#3-pagination-bound-validation) |  |
| FR-8.1 | Community 8 | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) | High |
| FR-8.2 | Community 8 | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) | Critical |
| FR-8.3 | Community 8 | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) | High |
| FR-8.4 | Community 8 | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) | Medium |
| BR-8.1 | Community 8 | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) |  |
| FR-8.1 | Community 8 | [5. Database-Independent Health Availability](#5-database-independent-health-availability) | Critical |
| FR-8.2 | Community 8 | [5. Database-Independent Health Availability](#5-database-independent-health-availability) | Critical |
| FR-8.3 | Community 8 | [5. Database-Independent Health Availability](#5-database-independent-health-availability) | High |
| FR-8.4 | Community 8 | [5. Database-Independent Health Availability](#5-database-independent-health-availability) | Critical |
| BR-8.1 | Community 8 | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |  |
| BR-8.2 | Community 8 | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |  |
| FR-0.1 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) | Critical |
| FR-0.2 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) | Critical |
| FR-0.3 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) | Critical |
| FR-0.4 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) | High |
| FR-0.5 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) | High |
| FR-0.6 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) | Critical |
| FR-0.7 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) | High |
| FR-0.8 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) | Critical |
| FR-0.9 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) | High |
| BR-0.1 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |  |
| BR-0.2 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |  |
| BR-0.3 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |  |
| BR-0.4 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |  |
| FR-0.1 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) | Critical |
| FR-0.2 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) | Critical |
| FR-0.3 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) | High |
| FR-0.4 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) | Critical |
| FR-0.5 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) | Critical |
| FR-0.6 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) | High |
| FR-0.7 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) | Critical |
| BR-0.1 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |  |
| BR-0.2 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |  |
| BR-0.3 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |  |
| FR-0.1 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) | Critical |
| FR-0.2 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) | Critical |
| FR-0.3 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) | Critical |
| FR-0.4 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) | High |
| FR-0.5 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) | Critical |
| FR-0.6 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) | High |
| FR-0.7 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) | High |
| BR-0.1 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) |  |
| BR-0.2 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) |  |
| FR-0.1 | Community 0 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) | Critical |
| FR-0.2 | Community 0 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) | Critical |
| FR-0.3 | Community 0 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) | Critical |
| FR-0.4 | Community 0 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) | High |
| FR-0.5 | Community 0 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) | High |
| BR-0.1 | Community 0 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |  |
| BR-0.2 | Community 0 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |  |
| BR-0.3 | Community 0 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |  |
| AREA-001 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) | Critical |
| AREA-002 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) | Critical |
| AREA-003 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) | Critical |
| AREA-004 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) | Critical |
| AREA-005 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) | High |
| AREA-006 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) | High |
| AREA-007 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) | Critical |
| AREA-008 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) | High |
| BR-0.1 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |  |
| BR-0.2 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |  |
| BR-0.3 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |  |
| BR-0.4 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |  |
| FR-0.1 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) | Critical |
| FR-0.2 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) | Critical |
| FR-0.3 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) | Critical |
| FR-0.4 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) | Critical |
| FR-0.5 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) | Critical |
| FR-0.6 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) | High |
| FR-0.7 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) | High |
| BR-0.1 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |  |
| BR-0.2 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |  |
| BR-0.3 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |  |
| BR-0.4 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |  |
| FR-0.1 | Community 0 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) | Critical |
| FR-0.2 | Community 0 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) | High |
| FR-0.3 | Community 0 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) | Critical |
| FR-0.4 | Community 0 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) | High |
| FR-0.5 | Community 0 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) | Critical |
| FR-0.6 | Community 0 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) | Critical |
| BR-0.1 | Community 0 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |  |
| BR-0.2 | Community 0 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |  |
| FR-0.1 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) | Critical |
| FR-0.2 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) | Critical |
| FR-0.3 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) | High |
| FR-0.4 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) | Critical |
| FR-0.5 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) | High |
| FR-0.6 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) | Medium |
| BR-0.1 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |  |
| BR-0.2 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |  |
| BR-0.3 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |  |
| FR-0.1 | Community 0 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) | Critical |
| FR-0.2 | Community 0 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) | Critical |
| FR-0.3 | Community 0 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) | High |
| FR-0.4 | Community 0 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) | Critical |
| FR-0.5 | Community 0 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) | High |
| BR-0.1 | Community 0 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |  |
| BR-0.2 | Community 0 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |  |
| BR-0.3 | Community 0 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |  |
| FR-0.1 | Community 0 | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) | Critical |
| FR-0.2 | Community 0 | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) | High |
| FR-0.3 | Community 0 | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) | Critical |
| FR-0.4 | Community 0 | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) | High |
| FR-0.5 | Community 0 | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) | Medium |
| BR-0.1 | Community 0 | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |  |
| BR-0.2 | Community 0 | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |  |
| FR-0.1 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) | Critical |
| FR-0.2 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) | High |
| FR-0.3 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) | High |
| FR-0.4 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) | High |
| FR-0.5 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) | Critical |
| FR-0.6 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) | High |
| FR-0.7 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) | Medium |
| FR-0.8 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) | High |
| BR-0.1 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |  |
| BR-0.2 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |  |
| BR-0.3 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |  |
| FR-0.1 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) | Critical |
| FR-0.2 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) | High |
| FR-0.3 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) | High |
| FR-0.4 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) | Critical |
| FR-0.5 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) | Critical |
| FR-0.6 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) | High |
| FR-0.7 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) | High |
| BR-0.1 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |  |
| BR-0.2 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |  |
| BR-0.3 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |  |
| BR-0.4 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |  |
| FR-0.1 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) | Critical |
| FR-0.2 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) | High |
| FR-0.3 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) | High |
| FR-0.4 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) | Medium |
| FR-0.5 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) | Critical |
| FR-0.6 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) | Critical |
| BR-0.1 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |  |
| BR-0.2 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |  |
| BR-0.3 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |  |
| FR-0.1 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) | High |
| FR-0.2 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) | Critical |
| FR-0.3 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) | High |
| FR-0.4 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) | Critical |
| FR-0.5 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) | High |
| FR-0.6 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) | High |
| BR-0.1 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |  |
| BR-0.2 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |  |
| BR-0.3 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |  |
| FR-0.1 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) | Critical |
| FR-0.2 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) | Critical |
| FR-0.3 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) | Critical |
| FR-0.4 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) | High |
| FR-0.5 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) | High |
| FR-0.6 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) | High |
| BR-0.1 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |  |
| BR-0.2 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |  |
| BR-0.3 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |  |
| FR-2.1 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) | High |
| FR-2.2 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) | High |
| FR-2.3 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) | High |
| FR-2.4 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) | Critical |
| FR-2.5 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) | High |
| FR-2.6 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) | Critical |
| FR-2.7 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) | Critical |
| FR-2.8 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) | Critical |
| BR-2.1 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |  |
| BR-2.2 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |  |
| BR-2.3 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |  |
| FR-2.1 | Community 2 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) | Critical |
| FR-2.2 | Community 2 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) | High |
| FR-2.3 | Community 2 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) | High |
| FR-2.4 | Community 2 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) | High |
| FR-2.5 | Community 2 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) | Medium |
| FR-2.6 | Community 2 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) | Medium |
| BR-2.1 | Community 2 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |  |
| BR-2.2 | Community 2 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |  |
| FR-2.1 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) | High |
| FR-2.2 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) | High |
| FR-2.3 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) | High |
| FR-2.4 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) | Medium |
| FR-2.5 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) | High |
| FR-2.6 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) | Medium |
| FR-2.7 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) | High |
| FR-2.8 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) | High |
| BR-2.1 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |  |
| BR-2.2 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |  |
| FR-2.1 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) | High |
| FR-2.2 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) | High |
| FR-2.3 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) | High |
| FR-2.4 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) | High |
| FR-2.5 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) | Critical |
| FR-2.6 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) | Medium |
| BR-2.1 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |  |
| BR-2.2 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |  |
| BR-2.3 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |  |
| FR-2.1 | Community 2 | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) | High |
| FR-2.2 | Community 2 | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) | High |
| FR-2.3 | Community 2 | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) | Medium |
| FR-2.4 | Community 2 | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) | Critical |
| FR-2.5 | Community 2 | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) | High |
| BR-2.1 | Community 2 | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |  |
| BR-2.2 | Community 2 | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |  |
| FR-2.1 | Community 2 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) | Critical |
| FR-2.2 | Community 2 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) | High |
| FR-2.3 | Community 2 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) | High |
| FR-2.4 | Community 2 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) | High |
| FR-2.5 | Community 2 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) | Critical |
| FR-2.6 | Community 2 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) | High |
| BR-2.1 | Community 2 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |  |
| BR-2.2 | Community 2 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |  |
| FR-2.1 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) | High |
| FR-2.2 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) | High |
| FR-2.3 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) | High |
| FR-2.4 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) | High |
| FR-2.5 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) | Medium |
| FR-2.6 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) | High |
| BR-2.1 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |  |
| BR-2.2 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |  |
| BR-2.3 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |  |
| FR-2.1 | Community 2 | [8. Catalog Route Registration](#8-catalog-route-registration) | Critical |
| FR-2.2 | Community 2 | [8. Catalog Route Registration](#8-catalog-route-registration) | Critical |
| FR-2.3 | Community 2 | [8. Catalog Route Registration](#8-catalog-route-registration) | High |
| FR-2.4 | Community 2 | [8. Catalog Route Registration](#8-catalog-route-registration) | High |
| FR-2.5 | Community 2 | [8. Catalog Route Registration](#8-catalog-route-registration) | High |
| BR-2.1 | Community 2 | [8. Catalog Route Registration](#8-catalog-route-registration) |  |
| BR-2.2 | Community 2 | [8. Catalog Route Registration](#8-catalog-route-registration) |  |
| FR-2.1 | Community 2 | [9. Application Router Hosting](#9-application-router-hosting) | Critical |
| FR-2.2 | Community 2 | [9. Application Router Hosting](#9-application-router-hosting) | Critical |
| FR-2.3 | Community 2 | [9. Application Router Hosting](#9-application-router-hosting) | High |
| FR-2.4 | Community 2 | [9. Application Router Hosting](#9-application-router-hosting) | High |
| FR-2.5 | Community 2 | [9. Application Router Hosting](#9-application-router-hosting) | Medium |
| BR-2.1 | Community 2 | [9. Application Router Hosting](#9-application-router-hosting) |  |
| BR-2.2 | Community 2 | [9. Application Router Hosting](#9-application-router-hosting) |  |
| FR-2.1 | Community 2 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) | High |
| FR-2.2 | Community 2 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) | Critical |
| FR-2.3 | Community 2 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) | High |
| FR-2.4 | Community 2 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) | High |
| FR-2.5 | Community 2 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) | Medium |
| FR-2.6 | Community 2 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) | Medium |
| BR-2.1 | Community 2 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |  |
| BR-2.2 | Community 2 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |  |
| FR-2.1 | Community 2 | [11. Catalog Page Fetching](#11-catalog-page-fetching) | High |
| FR-2.2 | Community 2 | [11. Catalog Page Fetching](#11-catalog-page-fetching) | High |
| FR-2.3 | Community 2 | [11. Catalog Page Fetching](#11-catalog-page-fetching) | High |
| FR-2.4 | Community 2 | [11. Catalog Page Fetching](#11-catalog-page-fetching) | High |
| FR-2.5 | Community 2 | [11. Catalog Page Fetching](#11-catalog-page-fetching) | Medium |
| BR-2.1 | Community 2 | [11. Catalog Page Fetching](#11-catalog-page-fetching) |  |
| BR-2.2 | Community 2 | [11. Catalog Page Fetching](#11-catalog-page-fetching) |  |
| FR-2.1 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) | Critical |
| FR-2.2 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) | High |
| FR-2.3 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) | High |
| FR-2.4 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) | Critical |
| FR-2.5 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) | High |
| FR-2.6 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) | Critical |
| BR-2.1 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) |  |
| BR-2.2 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) |  |
| BR-2.3 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) |  |
| FR-2.1 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) | High |
| FR-2.2 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) | Critical |
| FR-2.3 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) | Critical |
| FR-2.4 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) | High |
| FR-2.5 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) | Critical |
| FR-2.6 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) | High |
| FR-2.7 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) | High |
| BR-2.1 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |  |
| BR-2.2 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |  |
| FR-2.1 | Community 2 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) | High |
| FR-2.2 | Community 2 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) | Medium |
| FR-2.3 | Community 2 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) | High |
| FR-2.4 | Community 2 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) | High |
| FR-2.5 | Community 2 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) | Medium |
| FR-2.6 | Community 2 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) | Medium |
| BR-2.1 | Community 2 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |  |
| BR-2.2 | Community 2 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |  |
| FR-2.1 | Community 2 | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) | High |
| FR-2.2 | Community 2 | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) | Critical |
| FR-2.3 | Community 2 | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) | High |
| FR-2.4 | Community 2 | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) | High |
| FR-2.5 | Community 2 | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) | High |
| BR-2.1 | Community 2 | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) |  |

# Appendix C — Source citations

| Path | Lines | Topic | Section |
|:---|:---|:---|:---|
| backend/app/__init__.py | 1 | External dependencies | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) |
| backend/tests/__init__.py | 1 | External dependencies | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) |
| frontend/src/test-setup.ts | 1 | External dependencies | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) |
| frontend/src/vite-env.d.ts | 1 | External dependencies | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) |
| frontend/vite.config.ts | 1 | External dependencies | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| frontend/vitest.config.ts | 1 | External dependencies | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |
| frontend/package.json | 1 | Community 5 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
| frontend/package.json | 20 | Community 6 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| frontend/package.json | 27 | Community 6 | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |
| frontend/package.json | 21 | Community 6 | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |
| frontend/package.json | 22 | Community 6 | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) |
| frontend/package.json | 23 | Community 6 | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) |
| frontend/package.json | 24 | Community 6 | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) |
| frontend/package.json | 25 | Community 6 | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |
| frontend/package.json | 26 | Community 6 | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |
| frontend/package.json | 28 | Community 6 | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) |
| frontend/package.json | 29 | Community 6 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| frontend/package.json | 27 | Community 6 | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |
| frontend/package.json | 21 | Community 6 | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |
| frontend/package.json | 22 | Community 6 | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) |
| frontend/package.json | 23 | Community 6 | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |
| frontend/package.json | 24 | Community 6 | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |
| frontend/tsconfig.json | 1 | Community 3 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| frontend/tsconfig.json | 5 | Community 3 | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |
| frontend/tsconfig.json | 21 | Community 3 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |
| backend/app/core/config.py | 8 | Community 7 | [1. Environment-Based Application Settings](#1-environment-based-application-settings) |
| backend/app/core/config.py | 1 | Community 7 | [2. Application Configuration Loading](#2-application-configuration-loading) |
| backend/app/core/config.py | 27 | Community 7 | [3. Database URL Resolution for Runtime Storage](#3-database-url-resolution-for-runtime-storage) |
| backend/app/core/database.py | 13 | Community 7 | [4. SQLite Storage Path Preparation](#4-sqlite-storage-path-preparation) |
| backend/app/core/__init__.py | 1 | Community 7 | [5. Core Configuration Resource Exposure](#5-core-configuration-resource-exposure) |
| backend/app/core/config.py | 35 | Community 7 | [6. CORS Origin List Normalization](#6-cors-origin-list-normalization) |
| backend/app/models/catalog.py | 21 | Community 1 | [1. Published Title Metadata Persistence](#1-published-title-metadata-persistence) |
| backend/app/models/catalog.py | 14 | Community 1 | [2. Catalog Content Type Classification](#2-catalog-content-type-classification) |
| backend/app/models/catalog.py | 1 | Community 1 | [3. Published Catalog Metadata Definition](#3-published-catalog-metadata-definition) |
| backend/app/core/database.py | 24 | Community 1 | [4. Shared Declarative Persistence Foundation](#4-shared-declarative-persistence-foundation) |
| backend/app/core/seed.py | 1 | Community 1 | [5. Idempotent Development Catalog Seeding](#5-idempotent-development-catalog-seeding) |
| backend/tests/conftest.py | 1 | Community 1 | [6. File-Backed SQLite Application Test Setup](#6-file-backed-sqlite-application-test-setup) |
| backend/app/models/__init__.py | 1 | Community 1 | [7. Catalog Persistence Model Exposure](#7-catalog-persistence-model-exposure) |
| backend/tests/conftest.py | 17 | Community 1 | [8. Asynchronous Test Session Factory Provisioning](#8-asynchronous-test-session-factory-provisioning) |
| backend/tests/conftest.py | 36 | Community 1 | [9. Seeded Catalog Test Session Preparation](#9-seeded-catalog-test-session-preparation) |
| backend/tests/conftest.py | 49 | Community 1 | [10. Application Client Test Provisioning](#10-application-client-test-provisioning) |
| backend/app/repositories/catalog_repository.py | 36 | Community 1 | [11. Published Title Lookup](#11-published-title-lookup) |
| backend/app/repositories/catalog_repository.py | 22 | Community 1 | [12. Paginated Published Catalog Listing](#12-paginated-published-catalog-listing) |
| backend/app/core/database.py | 1 | Community 4 | [1. Asynchronous Database Resource Provisioning](#1-asynchronous-database-resource-provisioning) |
| backend/app/main.py | 1 | Community 4 | [2. Catalog Discovery Application Assembly](#2-catalog-discovery-application-assembly) |
| backend/app/core/seed.py | 17 | Community 4 | [3. Development Catalog and Account Data Initialization](#3-development-catalog-and-account-data-initialization) |
| backend/app/core/auth.py | 1 | Community 4 | [4. Protected Playback Bearer Token Validation](#4-protected-playback-bearer-token-validation) |
| backend/app/main.py | 17 | Community 4 | [5. Application Startup and Shutdown Coordination](#5-application-startup-and-shutdown-coordination) |
| backend/app/core/database.py | 42 | Community 4 | [6. Development Schema Creation](#6-development-schema-creation) |
| backend/app/core/database.py | 48 | Community 4 | [7. Database Engine Shutdown Disposal](#7-database-engine-shutdown-disposal) |
| backend/app/main.py | 34 | Community 4 | [8. Service Health Status Reporting](#8-service-health-status-reporting) |
| backend/app/repositories/catalog_repository.py | 14 | Community 10 | [1. Catalog Repository Session Initialization](#1-catalog-repository-session-initialization) |
| backend/app/services/catalog_service.py | 30 | Community 11 | [1. Catalog Title Lookup](#1-catalog-title-lookup) |
| backend/app/services/catalog_service.py | 18 | Community 12 | [1. Paginated Catalog Title Retrieval](#1-paginated-catalog-title-retrieval) |
| backend/app/schemas/catalog.py | 1 | Community 9 | [1. Public Catalog Response Schema Definition](#1-public-catalog-response-schema-definition) |
| backend/app/schemas/catalog.py | 10 | Community 9 | [2. Catalog Title Response Representation](#2-catalog-title-response-representation) |
| backend/app/schemas/catalog.py | 29 | Community 9 | [3. Paginated Catalog Title Response](#3-paginated-catalog-title-response) |
| backend/app/schemas/__init__.py | 1 | Community 9 | [4. Public Schema Package Exports](#4-public-schema-package-exports) |
| backend/tests/test_catalog_api.py | 1 | Community 8 | [1. Public Catalog API Contract Verification](#1-public-catalog-api-contract-verification) |
| backend/tests/test_catalog_api.py | 13 | Community 8 | [2. Published Catalog Title Listing with Pagination](#2-published-catalog-title-listing-with-pagination) |
| backend/tests/test_catalog_api.py | 23 | Community 8 | [3. Pagination Bound Validation](#3-pagination-bound-validation) |
| backend/tests/test_catalog_api.py | 30 | Community 8 | [4. Missing Catalog Title Response Handling](#4-missing-catalog-title-response-handling) |
| backend/tests/test_catalog_api.py | 6 | Community 8 | [5. Database-Independent Health Availability](#5-database-independent-health-availability) |
| backend/tests/test_playback_additional.py | 1 | Community 0 | [1. Playback Validation Boundary Coverage](#1-playback-validation-boundary-coverage) |
| backend/app/services/playback_service.py | 43 | Community 0 | [2. Entitled Playback Session Initialization](#2-entitled-playback-session-initialization) |
| backend/app/routers/playback.py | 1 | Community 0 | [3. Protected Playback Session API](#3-protected-playback-session-api) |
| backend/tests/test_playback_service.py | 1 | Community 0 | [4. Playback Domain Rule Verification](#4-playback-domain-rule-verification) |
| backend/app/services/playback_service.py | 1 | Community 0 | [5. Playback Entitlement and Signing Workflow](#5-playback-entitlement-and-signing-workflow) |
| backend/app/services/playback_service.py | 26 | Community 0 | [6. Playback Domain Failure Handling](#6-playback-domain-failure-handling) |
| backend/tests/test_playback_initialize_api.py | 1 | Community 0 | [7. Playback Initialization HTTP Contract Verification](#7-playback-initialization-http-contract-verification) |
| backend/app/services/session_store.py | 24 | Community 0 | [8. Concurrent Playback Session Management](#8-concurrent-playback-session-management) |
| backend/tests/test_playback_initialize_api.py | 25 | Community 0 | [9. Demo Entitlement Setup for Playback Verification](#9-demo-entitlement-setup-for-playback-verification) |
| backend/app/services/resume_store.py | 7 | Community 0 | [10. Playback Resume Offset Management](#10-playback-resume-offset-management) |
| backend/app/models/account.py | 62 | Community 0 | [11. Profile-Based Playback Eligibility](#11-profile-based-playback-eligibility) |
| backend/app/models/account.py | 46 | Community 0 | [12. Subscription-Based Playback Entitlement](#12-subscription-based-playback-entitlement) |
| backend/app/repositories/catalog_repository.py | 11 | Community 0 | [13. Catalog Content Lookup for Playback](#13-catalog-content-lookup-for-playback) |
| backend/app/routers/catalog.py | 1 | Community 0 | [14. Public Catalog Discovery API](#14-public-catalog-discovery-api) |
| backend/tests/test_playback_initialize_api.py | 16 | Community 0 | [15. Authenticated Playback Request Header Setup](#15-authenticated-playback-request-header-setup) |
| frontend/src/types.ts | 1 | Community 2 | [1. Catalog Content Type Definitions](#1-catalog-content-type-definitions) |
| frontend/src/types.ts | 3 | Community 2 | [2. Catalog Title Data Contract](#2-catalog-title-data-contract) |
| frontend/src/hooks/useCatalog.ts | 1 | Community 2 | [3. Catalog Data Loading State Management](#3-catalog-data-loading-state-management) |
| frontend/src/api/catalog.ts | 1 | Community 2 | [4. Catalog Service Request Integration](#4-catalog-service-request-integration) |
| frontend/src/components/catalog/CatalogRail.tsx | 1 | Community 2 | [5. Catalog Rail Title Presentation](#5-catalog-rail-title-presentation) |
| frontend/src/pages/CatalogPage.tsx | 1 | Community 2 | [6. Catalog Browsing Page Composition](#6-catalog-browsing-page-composition) |
| frontend/src/hooks/useCatalog.ts | 15 | Community 2 | [7. Paginated Catalog Retrieval Workflow](#7-paginated-catalog-retrieval-workflow) |
| frontend/src/routes.tsx | 1 | Community 2 | [8. Catalog Route Registration](#8-catalog-route-registration) |
| frontend/src/App.tsx | 1 | Community 2 | [9. Application Router Hosting](#9-application-router-hosting) |
| frontend/src/components/catalog/TitleCard.tsx | 1 | Community 2 | [10. Selectable Catalog Title Cards](#10-selectable-catalog-title-cards) |
| frontend/src/api/catalog.ts | 16 | Community 2 | [11. Catalog Page Fetching](#11-catalog-page-fetching) |
| frontend/src/pages/CatalogPage.tsx | 5 | Community 2 | [12. Catalog Page Rendering](#12-catalog-page-rendering) |
| frontend/src/api/catalog.ts | 6 | Community 2 | [13. Catalog API Response Handling](#13-catalog-api-response-handling) |
| frontend/src/pages/CatalogPage.test.tsx | 1 | Community 2 | [14. Catalog Page Rendering Verification](#14-catalog-page-rendering-verification) |
| frontend/src/api/catalog.ts | 21 | Community 2 | [15. Individual Catalog Title Fetching](#15-individual-catalog-title-fetching) |
