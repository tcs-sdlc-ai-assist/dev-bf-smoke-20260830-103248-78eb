# Community 3

## Contents

- [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy)
- [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability)
- [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage)
- [Slice relationships](#slice-relationships)
- [Area flow](#area-flow)
- [Appendix A — Requirement ID index](#appendix-a-requirement-id-index)
- [Appendix B — Source citations](#appendix-b-source-citations)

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

## Appendix A — Requirement ID index

| ID | Name | Priority | Section |
|:---|:---|:---|:---|
| FR-3.1 | Enforce Strict Type Checking | Critical | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| FR-3.2 | Compile for the Supported Browser Baseline | High | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| FR-3.3 | Use Bundler-Compatible Module Resolution | High | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| FR-3.4 | Validate React JSX Sources | High | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| FR-3.5 | Restrict Compilation Scope and Source Language | Medium | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| FR-3.6 | Perform Validation Without TypeScript Output | High | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| FR-3.7 | Preserve Import Compatibility and File Casing | Medium | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| BR-3.1 | Frontend TypeScript validation shall be diagnostic-only and shall not generate emitted JavaScript or declaration artifacts. |  | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| BR-3.2 | Unused local variables and unused parameters shall not independently fail TypeScript compilation. |  | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| FR-3.1 | Provide DOM Type Declarations | High | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |
| FR-3.2 | Provide Browser Iterable Type Declarations | Critical | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |
| FR-3.3 | Provide ES2020 Standard Library Types | High | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |
| FR-3.4 | Apply Library Configuration to Frontend Sources | High | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |
| FR-3.5 | Validate Types Without JavaScript Emission | Medium | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |
| BR-3.1 | Browser API declarations shall be supplied through the configured DOM and DOM.Iterable libraries. |  | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |
| BR-3.2 | Modern JavaScript declarations shall be supplied through the ES2020 library configuration. |  | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |
| FR-3.1 | Include Vite Configuration in Type Checking | Critical | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |
| FR-3.2 | Include Frontend Source in Type Checking | High | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |
| FR-3.3 | Enforce Strict Type Checking | Critical | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |
| FR-3.4 | Resolve Bundler-Style Modules | High | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |
| FR-3.5 | Support JSON Module Imports | Medium | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |
| FR-3.6 | Prevent Compiler Output Emission | High | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |
| BR-3.1 | Vite configuration shall be explicitly included in compiler input rather than relying solely on source-directory inclusion. |  | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |
| BR-3.2 | Type checking shall use strict TypeScript semantics for all included files. |  | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |

## Appendix B — Source citations

| Symbol / node | Path | Lines | Section |
|:---|:---|:---|:---|
| frontend_tsconfig | frontend/tsconfig.json | 1 | [1. Frontend TypeScript Compilation Policy](#1-frontend-typescript-compilation-policy) |
| ref_dom_iterable | frontend/tsconfig.json | 5 | [2. Browser Iterable API Type Availability](#2-browser-iterable-api-type-availability) |
| ref_vite_config_ts | frontend/tsconfig.json | 21 | [3. Vite Configuration Type-Checking Coverage](#3-vite-configuration-type-checking-coverage) |
