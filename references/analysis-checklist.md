# Analysis Checklist Reference

Read this reference during Phase 1 before designing the guide roadmap or writing any lesson. Inspect real files across all relevant categories so the curriculum reflects how the repository actually works.

## 1. Repository Boundaries and Structure

- Top-level files and directories
- Source code roots and module/package boundaries
- Test directories and fixture folders
- Existing documentation, design notes, architecture decision records, and diagrams
- Build, packaging, ignore files (such as `.dockerignore`, `.gitignore`), CI/CD, and deployment directories
- Generated, compiled, cache, or vendored directories to exclude from teaching (for example, dependency caches, build outputs, lockfiles beyond noting their existence)

## 2. Stack, Tooling, and Manifests

- Primary programming language(s) and runtime version files
- Dependency manifests and scripts/task runners
- Formatter, linter, and static type-checker configs
- Exact documented install, dev, build, run, and test commands
- Available local runtimes and tools versus missing/unavailable ones

## 3. Entry Points and Execution Flow

- Where execution begins (server bootstrap, CLI main, library exports, browser root, worker/cron entrypoint)
- How configuration, timeouts, connection pooling, security headers, and environment variables are loaded and validated (names and purpose only; never record secret values)
- How requests, commands, messages, or user actions are routed to handlers
- Lifecycle of one typical operation from input to output

## 4. Data, State, and Domain Logic

- Core domain abstractions, entities, types, and invariants
- Data schemas, migrations, persistence layers, or file formats
- State management and concurrency/async patterns
- Non-trivial algorithms, calculations, parsing rules, or transformations
- Boundary conditions, edge cases, and unused or stub helper functions/classes enforced or left in code

## 5. Security, Errors, and Integrations

- Authentication, authorization, and data-isolation boundaries
- Input validation, sanitization, and guardrails
- Error handling strategy and custom error shapes
- External APIs, databases, queues, file systems, or third-party SDKs (and any mocks/fakes used in tests)
- Sensitive file patterns to never quote (environment files with real values, private keys, credentials, secrets)

## 6. Evidence and Test Coverage

- Unit, integration, and end-to-end test files
- Shared fixtures, factories, or test helpers
- CI pipeline steps that run automatically
- Features or modules with no automated test coverage (note these honestly in the guide rather than inventing verification)

## Internal Readiness Gate Before Writing

Confirm you can answer each item with exact inspected file paths:

- What problem does the repository solve in one plain-English paragraph?
- What are its 3 to 10 most important components, and how do they connect?
- What concepts must a beginner learn *before* reading the core code?
- Which exact commands can be run locally versus which depend on external services or missing runtimes?
- Does `self-learning-guide/` already exist at the repository root?
