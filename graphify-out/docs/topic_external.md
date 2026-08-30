# External dependencies

## Contents

- [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure)
- [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization)
- [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup)
- [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration)
- [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration)
- [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration)
- [Slice relationships](#slice-relationships)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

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

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-1.1 | Expose the Application Package | High | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) |
| FR-1.2 | Identify the Package Purpose | Medium | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) |
| FR-1.3 | Maintain Package-Level Import Safety | High | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) |
| FR-1.4 | Preserve the Catalog Application Identity | Medium | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) |
| BR-1.1 | The package-level module represents the Lantern catalog application package, as declared at backend/app/__init__.py:1. |  | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) |
| FR-1.1 | Define Catalog Test Package Purpose | High | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) |
| FR-1.2 | Contain Catalog Service Tests | High | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) |
| FR-1.3 | Contain Catalog API Tests | High | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) |
| FR-1.4 | Preserve Unified Test Scope | Medium | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) |
| BR-1.1 | This package is designated for catalog service and API tests. |  | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) |
| FR-1.1 | Register DOM Matchers for Vitest | High | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) |
| FR-1.2 | Use React Testing Library Cleanup | High | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) |
| FR-1.3 | Register Post-Test Cleanup | Critical | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) |
| FR-1.4 | Isolate Rendered Test State | Critical | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) |
| BR-1.1 | Frontend tests shall be isolated by clearing React Testing Library render state after every test. |  | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) |
| FR-1.1 | Reference Vite Client Declarations | Critical | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) |
| FR-1.2 | Load Vite Client Ambient Types | High | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) |
| FR-1.3 | Support Type-Checked Vite Client Usage | High | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) |
| FR-1.4 | Preserve the Client Type Reference | Medium | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) |
| BR-1.1 | The frontend client type environment shall source Vite client declarations through the vite/client package reference defined in frontend/src/vite-env.d.ts:1. |  | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) |
| FR-1.1 | Derive Configuration from Build Mode | High | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| FR-1.2 | Restrict Loaded Environment Variables | High | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| FR-1.3 | Enable React Build Support | Critical | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| FR-1.4 | Proxy API Requests | Critical | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| FR-1.5 | Use Configured or Local Backend Target | High | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| FR-1.6 | Preserve Target-Origin Request Handling | Medium | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| BR-1.1 | The configured `VITE_PROXY_TARGET` takes precedence over the local default backend target. |  | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| BR-1.2 | Only requests under the `/api` path are subject to development-server proxying. |  | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| FR-1.1 | Load React Test Support | High | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |
| FR-1.2 | Use Browser-Like Test Environment | Critical | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |
| FR-1.3 | Run Shared Test Setup | High | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |
| FR-1.4 | Select Component Test Files | High | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |
| FR-1.5 | Exclude End-to-End Tests | Critical | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |
| BR-1.1 | Only files matching src/**/*.test.tsx are selected for this test configuration. |  | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |
| BR-1.2 | Files under e2e/** are excluded even when they are otherwise available to the test runner. |  | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| backend_app_init | backend/app/__init__.py | 1 | [1. Catalog Application Package Exposure](#1-catalog-application-package-exposure) |
| backend_tests_init | backend/tests/__init__.py | 1 | [2. Catalog Service and API Test Package Initialization](#2-catalog-service-and-api-test-package-initialization) |
| frontend_src_test_setup | frontend/src/test-setup.ts | 1 | [3. Frontend DOM Matcher Test Environment Setup](#3-frontend-dom-matcher-test-environment-setup) |
| frontend_src_vite_env_d | frontend/src/vite-env.d.ts | 1 | [4. Vite Client Type Environment Integration](#4-vite-client-type-environment-integration) |
| frontend_vite_config | frontend/vite.config.ts | 1 | [5. Frontend Build Environment Configuration](#5-frontend-build-environment-configuration) |
| frontend_vitest_config | frontend/vitest.config.ts | 1 | [6. Frontend Test Runner Configuration](#6-frontend-test-runner-configuration) |
