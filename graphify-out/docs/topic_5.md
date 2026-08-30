# Community 5

## Contents

- [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration)
- [Related topics](#related-topics)
- [Slice relationships](#slice-relationships)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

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

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-5.1 | Development Server Command | High | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
| FR-5.2 | Type-Checked Production Build | Critical | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
| FR-5.3 | Automated Unit-Test Execution | High | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
| FR-5.4 | End-to-End Test Execution | High | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
| FR-5.5 | Chromium Browser Installation | Medium | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
| FR-5.6 | Declared Frontend Runtime Toolchain | High | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
| FR-5.7 | Declared Frontend Test and Type Toolchain | High | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
| BR-5.1 | The frontend package must remain private and shall not be configured as a publishable package. Cite frontend/package.json:3. |  | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
| BR-5.2 | The frontend package shall use ECMAScript module semantics. Cite frontend/package.json:5. |  | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| frontend_package | frontend/package.json | 1 | [1. Frontend Build, Development, and Dependency Configuration](#1-frontend-build-development-and-dependency-configuration) |
