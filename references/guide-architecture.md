# Guide Architecture Reference

Read this reference during Phase 2 and Phase 3 when designing the folder layout, roadmap scale, navigation, and completion criteria for a generated `self-learning-guide/`.

## Core Design Goals

- A complete beginner who has never seen the repository should be able to open `self-learning-guide/README.md` and navigate from start to finish without external guidance.
- Every folder and file name should be predictable, lowercase kebab-case, and numbered in reading order.
- The original repository stays read-only while learning. Any exercises that create or edit files direct the learner to a separate workspace folder or a temporary copy.

## Standard Directory Layout

Adapt the part folders to match the actual repository architecture. Do not force generic layers that do not exist in the codebase.

- `self-learning-guide/README.md` — Start-here landing page, roadmap table, progress checklist, links to glossary and troubleshooting
- `self-learning-guide/glossary.md` — Alphabetical plain-English definitions tagged with first-appearance lesson numbers
- `self-learning-guide/troubleshooting.md` — Optional shared symptom-to-fix table for setup, config, and runtime issues (include for medium/large repos)
- `self-learning-guide/tools/check_guide.py` — Optional zero-dependency verification script copied from this skill
- `self-learning-guide/00-start-here/` — Orientation, prerequisites, environment inspection, terminal/tool basics
- `self-learning-guide/01-<topic>/` — First foundational layer (core concepts, domain vocabulary, or language/runtime basics relevant to this repo)
- `self-learning-guide/02-<topic>/` ... `NN-<topic>/` — Progressive layers moving from data/core logic to interfaces, integrations, tests, and operations/deployment

Inside each numbered part folder:

- `README.md` — Part overview, estimated time, prerequisite links, lesson table, next-part link
- `01-<lesson-slug>.md`, `02-<lesson-slug>.md`, ... — Sequential lessons numbered within the part

## Scaling Roadmap by Repository Size

| Repository size | Typical parts | Typical lessons per part | Strategy |
| --- | --- | --- | --- |
| Small (single tool, CLI, small library) | 2 to 4 parts | 2 to 4 lessons | Complete the entire guide in one pass. |
| Medium (service, web app, multi-module package) | 5 to 8 parts | 3 to 7 lessons | Cover every major subsystem; group closely related small files into one lesson. |
| Large (monorepo, multi-service platform) | 8+ parts | 4 to 10 lessons | Work in stages: create the full roadmap, glossary scaffold, and early parts first, then clearly list remaining parts for follow-up runs without silently skipping core components. |

## Recommended Part Progression Pattern

Adapt these conceptual stages to whatever stack and architecture the repository uses:

1. **Start here & orientation** — How the guide works, what the project solves, required tools, basic navigation and commands.
2. **Core prerequisites** — Only the language, runtime, protocol, or domain fundamentals needed to read this specific codebase without assuming prior mastery.
3. **Architecture & entry points** — High-level request, event, or command journey; configuration loading; project layout.
4. **Data & state** — Models, schemas, storage, validation rules, migrations, or in-memory state structures.
5. **Core logic & domain rules** — Key algorithms, business rules, or processing pipelines (include a pen-and-paper walkthrough lesson when non-trivial math or state transitions exist).
6. **Interfaces & boundaries** — APIs, CLI commands, UI pages/components, event handlers, or public library surfaces.
7. **External integrations & safety** — Third-party services, parsers, auth, permissions, guardrails, and failure handling.
8. **Testing, verification & operations** — Automated test suites, linting/type-checking, containerization, CI workflows, and deployment/safety checklists.

## Navigation & Progress Requirements

- **Root `README.md`** must include:
  - Plain-language summary of what the repository does
  - Clear rules for how to study with the guide
  - Full roadmap table with part number, folder link, summary, and realistic time estimate
  - Copyable Markdown checklist covering every part (and optionally key milestones)
  - Direct link to `00-start-here/README.md`
- **Every Part `README.md`** must include:
  - Heading with part number and title
  - Time estimate and explicit prerequisite links
  - Lesson table linking every lesson file in order
  - Link to the previous part (when applicable) and the next part
- **Every Lesson** must include:
  - Heading with part and lesson number (for example, `1.2 · Title`)
  - Time estimate and explicit prerequisite link
  - Navigation links at the bottom (`Previous`, `Part Index`, `Next`)
- **Final Lesson** must include:
  - Summary of the full system learned
  - Concrete completion criteria (what the learner can now read, trace, verify, and modify safely)
  - Safety/production checklist (if applicable to the project)
  - Suggested next explorations grounded in actual project docs or open extension points

## Realistic Time Estimates

Estimate honestly based on reading density, number of lines explained, and hands-on steps:

- Orientation or short conceptual reading: 10 to 20 minutes
- Small file walkthrough or focused inspection exercise: 20 to 35 minutes
- Complex subsystem, state machine, or test-suite lesson: 40 to 60 minutes
- Sum lesson estimates cleanly to produce each part's total estimate.
