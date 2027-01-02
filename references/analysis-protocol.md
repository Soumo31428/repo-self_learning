# Repository Analysis Protocol

Load this reference during Phase 1 before designing the roadmap. The goal is to build an evidence-based map of the actual repository so every lesson reflects verified implementation rather than assumptions.

## Evidence Ledger

Maintain an internal evidence ledger while inspecting the repository:

| ID | Claim | Evidence (`path:start-end` or command) | Status | Planned Lesson |
|---|---|---|---|---|
| E1 | Primary entry point | `<file>:<lines>` | verified | Part 1 |
| E2 | Auth/access guardrail | `<file>:<lines>` | verified | Part 3 |
| E3 | External integration behavior | README + config names | partially verified | Part 5 |

Status definitions:
- **verified**: Directly observed in inspected source code, tests, configs, or executed command output.
- **partially verified**: Supported by partial static evidence, but runtime or external-service behavior could not be observed locally.
- **unverified**: Inferred or unavailable; must be explicitly labeled **Unverified** wherever referenced in the guide.

Publish the synthesized architectural conclusions (not raw authoring scratch notes) in `appendices/repository-map.md`.

## Inspection Sequence

Perform these steps read-only, skipping vendored, generated, and dependency directories:

1. **Preflight**: Resolve the repository root (`git rev-parse --show-toplevel` if Git is available), check working-tree status without altering it, and confirm whether `self-learning-guide/` already exists.
2. **Inventory**: Map top-level directories, languages, package/build manifests, documentation, test folders, and environment templates. For large repositories, start from manifests and entry points rather than reading arbitrary files.
3. **Manifests and docs**: Inspect root `README`, architecture docs, dependency manifests, build configs, container/CI files, and `.env.example` (variable names only, never secret values). Treat documentation claims as unverified until confirmed in code.
4. **Entry points**: Locate server bootstraps, CLI entry points, main functions, route/command registries, worker entry points, and package scripts. Trace from entry point to the first meaningful behavior.
5. **Components by responsibility**: Group modules by responsibility (request handling, domain logic, persistence, auth, background jobs, integrations, UI, config). Record each component's purpose, key files/symbols, inputs/outputs, dependencies, tests, and line ranges.
6. **Data and state**: Inspect models, schemas, migrations, queries, caches, queues, file storage, and fixtures. Trace how data is validated, stored, and transformed without exposing real data or credentials.
7. **End-to-end runtime trace**: Pick one representative real behavior (request, command, job, or library call) and trace it from entry point through validation, dispatch, domain logic, persistence/side effects, and error paths. Use this for the capstone or `appendices/end-to-end-walkthrough.md`.
8. **Tests**: Inspect test frameworks, commands, fixtures, and coverage. Do not claim tests pass unless they were actually executed.
9. **External boundaries**: List external APIs, databases, queues, auth providers, or third-party services by name, where they are configured, how failures are handled, and whether local runs work without them.
10. **Build and operations**: Inspect build scripts, container definitions, CI workflows, health checks, and release steps where present, explaining only what clarifies how the system operates.
11. **Explicit gaps**: Record components not inspected, commands not executable locally, missing services/credentials, or contradictions between docs and code.
12. **Component-to-lesson and snippet coverage check**: Map every major component to at least one lesson or appendix before writing. Core files (entry points, models, views, services, selectors, serializers, key tests, and build/CI configs) should include at least one verbatim `<!-- source: path:start-end -->` excerpt, not just a path mention in a table. Also note unused/stub helpers, ignore files (such as `.dockerignore`), and any concept where this repo differs from textbook defaults. If a component is intentionally deferred (e.g., staged large repository), state it explicitly.

## Handling Special Cases

- **Large repositories / monorepos**: Explain shared boundaries first, generate Stage 1 (root roadmap, `00-start-here/`, architecture/core-flow part, `appendices/repository-map.md`), and present a clear stage plan for remaining subsystems with an explicit coverage report.
- **Unfamiliar stacks**: Learn conventions from manifests, entry points, and tests rather than assuming idioms from another language. Define stack-specific terms before using them and mark uncertain runtime details as unverified.
- **No runnable environment or no tests**: Continue with static analysis, explain how the learner can verify locally, and teach static tracing and hand-worked checks as verification alternatives.
