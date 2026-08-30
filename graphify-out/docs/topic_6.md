# Community 6

## Contents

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
- [Related topics](#related-topics)
- [Slice relationships](#slice-relationships)
- [Area flow](#area-flow)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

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

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-6.1 | Declare browser testing support | High | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| FR-6.2 | Declare unit testing runtime | High | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| FR-6.3 | Declare DOM test environment | High | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| FR-6.4 | Declare React testing libraries | High | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| FR-6.5 | Declare TypeScript compiler and React type definitions | Critical | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| FR-6.6 | Provide DOM assertion matchers | Medium | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| BR-6.1 | Development and test tool versions shall be explicitly pinned in the frontend package declaration rather than left unspecified. |  | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| BR-6.2 | Browser testing shall use the Chromium installation workflow associated with the declared Playwright test package. |  | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| FR-6.1 | Declare the jsdom DOM Environment | High | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |
| FR-6.2 | Scope jsdom to Development Tooling | High | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |
| FR-6.3 | Provide a Test Runner Entry Point | High | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |
| FR-6.4 | Maintain DOM Test Library Compatibility | Medium | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |
| FR-6.5 | Maintain DOM Assertion Support | Medium | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |
| BR-6.1 | jsdom shall remain a development dependency and shall not be moved into the production dependencies list. |  | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |
| BR-6.2 | The DOM environment version shall be pinned to 25.0.1 unless the package manifest is intentionally updated. |  | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |
| FR-6.1 | Provide Playwright Test Dependency | Critical | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |
| FR-6.2 | Execute End-to-End Test Suite | Critical | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |
| FR-6.3 | Install Chromium for Browser Tests | High | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |
| FR-6.4 | Keep Browser Tests Separate from Unit Tests | High | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |
| BR-6.1 | Browser automation tests require the Playwright-provisioned Chromium installation command to be available when Chromium is not already installed. |  | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |
| BR-6.2 | The browser automation runner version shall remain pinned to @playwright/test 1.49.1 as declared by the development dependency. |  | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |
| FR-6.1 | Declare DOM Assertion Library | High | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) |
| FR-6.2 | Pin Assertion Library Version | High | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) |
| FR-6.3 | Keep Test Library Development Scoped | Medium | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) |
| FR-6.4 | Support Vitest Test Execution | High | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) |
| BR-6.1 | The frontend test assertion library version shall be declared as 6.6.3 for @testing-library/jest-dom, as specified in frontend/package.json:22. |  | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) |
| FR-6.1 | Declare React Testing Library | High | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) |
| FR-6.2 | Pin Testing Library Version | High | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) |
| FR-6.3 | Restrict Tooling to Development Scope | Medium | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) |
| FR-6.4 | Enable Component-Focused Test Authoring | High | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) |
| BR-6.1 | React component rendering and verification tooling is maintained as a development dependency at version 16.1.0 (frontend/package.json:23). |  | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) |
| FR-6.1 | Declare User Interaction Test Library | High | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) |
| FR-6.2 | Pin Test Library Version | High | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) |
| FR-6.3 | Keep Test Tooling Out of Production Dependencies | Medium | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) |
| FR-6.4 | Support Frontend Test Authoring | Medium | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) |
| BR-6.1 | Simulated user interaction tooling shall use the declared @testing-library/user-event version 14.5.2 until the package manifest is intentionally updated (frontend/package.json:24). |  | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) |
| FR-6.1 | Provide React Type Declarations | High | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |
| FR-6.2 | Keep React Typing Version Explicit | High | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |
| FR-6.3 | Support TypeScript Build Validation | High | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |
| FR-6.4 | Separate Development Typings from Runtime Dependencies | Medium | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |
| FR-6.5 | Align React Type Support with Frontend Package Management | Medium | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |
| BR-6.1 | React type declarations are a development dependency and shall not be treated as a production runtime package. |  | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |
| BR-6.2 | The React declaration package version shall remain explicitly specified as 18.3.12. |  | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |
| FR-6.1 | Provide React DOM Type Definitions | High | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |
| FR-6.2 | Pin Type Definition Version | High | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |
| FR-6.3 | Align With React DOM Runtime Version | High | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |
| FR-6.4 | Validate Types Before Packaging | Critical | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |
| FR-6.5 | Provide Complementary React Types | Medium | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |
| BR-6.1 | React DOM type definitions are development-only tooling dependencies and are declared under devDependencies rather than dependencies. frontend/package.json:20; frontend/package.json:26 |  | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |
| BR-6.2 | The build workflow must complete TypeScript checking without emitting compiled TypeScript output before Vite packaging begins. frontend/package.json:8 |  | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |
| FR-6.1 | Provide TypeScript Compiler | Critical | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) |
| FR-6.2 | Pin Compiler Version | High | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) |
| FR-6.3 | Support Pre-Bundle Type Validation | High | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) |
| FR-6.4 | Keep Compiler as Development Tooling | Medium | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) |
| BR-6.1 | TypeScript compiler version changes must be made explicitly by updating the pinned version declared in frontend/package.json:28. |  | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) |
| FR-6.1 | Provide a unit-test command | High | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| FR-6.2 | Declare the Vitest test runner | Critical | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| FR-6.3 | Keep unit testing separate from end-to-end testing | High | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| FR-6.4 | Support frontend component test utilities | Medium | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| FR-6.5 | Support browser-like unit-test execution | Medium | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| FR-6.6 | Support DOM assertion extensions | Low | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| BR-6.1 | Frontend unit tests shall be invoked through `vitest run`, which completes the configured test run rather than starting an interactive test process. |  | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| BR-6.2 | Browser-based end-to-end tests shall remain distinct from the Vitest unit-test workflow. |  | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| FR-6.1 | Declare DOM Runtime Dependency | High | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |
| FR-6.2 | Pin jsdom Release | High | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |
| FR-6.3 | Keep jsdom Outside Production Dependencies | Medium | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |
| FR-6.4 | Resolve DOM Runtime During Toolchain Installation | High | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |
| BR-6.1 | The jsdom dependency version shall remain explicitly pinned to 25.0.1 unless the frontend dependency manifest is intentionally updated. |  | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |
| BR-6.2 | The DOM runtime package shall remain a development dependency and shall not be treated as an application production dependency. |  | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |
| FR-6.1 | Pin Playwright Test Framework Version | Critical | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |
| FR-6.2 | Execute End-to-End Test Command | Critical | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |
| FR-6.3 | Install Chromium Test Browser | High | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |
| FR-6.4 | Resolve Local Test Tooling | High | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |
| BR-6.1 | Browser end-to-end testing shall use the Playwright test framework version declared in the project development dependencies. |  | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |
| BR-6.2 | The supported browser installation workflow shall install Chromium through the provided project script. |  | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |
| FR-6.1 | Declare DOM Matcher Package | High | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) |
| FR-6.2 | Use an Exact Dependency Version | High | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) |
| FR-6.3 | Restrict Package to Development Tooling | Medium | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) |
| FR-6.4 | Provide DOM Matcher Resolution for Tests | High | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) |
| BR-6.1 | @testing-library/jest-dom shall be maintained as a development dependency at the declared version 6.6.3. |  | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) |
| FR-6.1 | Declare React Testing Library | High | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |
| FR-6.2 | Resolve the Declared Version | High | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |
| FR-6.3 | Keep Test Utilities Out of Runtime Dependencies | Medium | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |
| FR-6.4 | Support Vitest Test Execution | High | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |
| FR-6.5 | Provide Supporting Test Dependencies | Medium | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |
| BR-6.1 | @testing-library/react shall be maintained as a development dependency at version 16.1.0, as declared in frontend/package.json:23. |  | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |
| BR-6.2 | Frontend tests shall be executed through the Vitest run command configured in frontend/package.json:8. |  | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |
| FR-6.1 | Declare User Interaction Testing Library | High | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |
| FR-6.2 | Pin User Event Library Version | High | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |
| FR-6.3 | Restrict Library to Development Dependencies | Medium | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |
| FR-6.4 | Support Interaction Tests in the Test Workflow | High | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |
| BR-6.1 | The @testing-library/user-event package shall remain a development dependency because the manifest places it under devDependencies rather than dependencies. frontend/package.json:20, frontend/package.json:24 |  | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |
| BR-6.2 | The user interaction testing dependency shall use the declared 14.5.2 version baseline unless the frontend dependency manifest is intentionally updated. frontend/package.json:24 |  | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| frontend_package_devdependencies | frontend/package.json | 20 | [1. Frontend Development and Test Toolchain Declaration](#1-frontend-development-and-test-toolchain-declaration) |
| frontend_package_devdependencies_jsdom | frontend/package.json | 27 | [2. DOM Environment for Frontend Test Execution](#2-dom-environment-for-frontend-test-execution) |
| frontend_package_devdependencies_playwright_test | frontend/package.json | 21 | [3. Browser Automation Test Execution](#3-browser-automation-test-execution) |
| frontend_package_devdependencies_testing_library_jest_dom | frontend/package.json | 22 | [4. DOM Assertion Support for Component Tests](#4-dom-assertion-support-for-component-tests) |
| frontend_package_devdependencies_testing_library_react | frontend/package.json | 23 | [5. React Component Rendering and Verification](#5-react-component-rendering-and-verification) |
| frontend_package_devdependencies_testing_library_user_event | frontend/package.json | 24 | [6. Simulated User Interaction Testing](#6-simulated-user-interaction-testing) |
| frontend_package_devdependencies_types_react | frontend/package.json | 25 | [7. React Type Definition Provisioning](#7-react-type-definition-provisioning) |
| frontend_package_devdependencies_types_react_dom | frontend/package.json | 26 | [8. React DOM Type Definition Provisioning](#8-react-dom-type-definition-provisioning) |
| frontend_package_devdependencies_typescript | frontend/package.json | 28 | [9. TypeScript Compilation Tooling](#9-typescript-compilation-tooling) |
| frontend_package_devdependencies_vitest | frontend/package.json | 29 | [10. Frontend Unit Test Execution](#10-frontend-unit-test-execution) |
| jsdom | frontend/package.json | 27 | [11. DOM Runtime Dependency Resolution](#11-dom-runtime-dependency-resolution) |
| playwright_test | frontend/package.json | 21 | [12. Browser Test Framework Dependency Resolution](#12-browser-test-framework-dependency-resolution) |
| testing_library_jest_dom | frontend/package.json | 22 | [13. DOM Matcher Dependency Resolution](#13-dom-matcher-dependency-resolution) |
| testing_library_react | frontend/package.json | 23 | [14. React Testing Dependency Resolution](#14-react-testing-dependency-resolution) |
| testing_library_user_event | frontend/package.json | 24 | [15. User Interaction Testing Dependency Resolution](#15-user-interaction-testing-dependency-resolution) |
