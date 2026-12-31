---
name: repo-self-learning-guide
description: Creates or updates an ordered, beginner-friendly self-learning course for an existing software repository in self-learning-guide/. It adapts the module sequencing, course map, checklist, and lesson rhythm of the Business Management self-learning guide to the actual project. Use when a user wants to understand, learn, onboard to, or generate a course for a codebase.
---

# Repository Self-Learning Guide Builder

## Goal

Create a project-specific course inside `<repository-root>/self-learning-guide/` that helps a learner understand the **existing codebase** from foundations to end-to-end behavior. Use the teaching structure of this reference guide, not its application content:

- Style reference: https://github.com/Soumo31428/business-management/tree/main/self-learning-guide
- Course index example: https://github.com/Soumo31428/business-management/blob/main/self-learning-guide/README.md

The reference guide sequences concepts into numbered parts, uses a course map and progress checklist, and repeats a beginner-friendly lesson rhythm: Read, Do, Check, Line by line, If it didn't work, Quiz. Reinterpret that rhythm for the current repository. Do not copy its business logic, explanations, code, file contents, or lesson titles.

## Default behavior

- Treat the current workspace root as the target repository unless the user specifies another path.
- Use the exact output folder name `self-learning-guide/`.
- Teach the code that exists. Do not turn the course into a from-scratch rebuild unless the user explicitly asks for a build-along course.
- Optimize for low token use: inspect compact inventories first, read only relevant source slices, save findings to files, and do not re-analyze completed modules without a reason.
- Do not install dependencies, start services, run migrations, execute project code, make network calls, or edit application files. The guide is documentation-only by default. You may run the read-only inventory script bundled with this skill. Run tests or other project commands only when the user explicitly authorizes it.
- Do not overwrite existing guide files blindly. Inspect them first, preserve valid user edits, and update only stale or missing content. If there is an unrelated existing `self-learning-guide/`, explain the conflict in a short report and avoid destructive changes.

## Workflow

### 1. Inventory the repository cheaply

1. Locate the repository root, README, dependency manifests, settings/configuration, source directories, task/worker entry points, and tests.
2. If available, run `scripts/repo_inventory.py` with the repository root to collect a compact, read-only inventory. Find the script relative to this skill directory; if Antigravity does not expose the skill path or script execution is unavailable, inspect the top-level tree and key manifests directly.
3. Exclude generated and high-noise directories such as `.git`, `.venv`, `venv`, `node_modules`, caches, build outputs, coverage reports, and vendored dependencies.
4. Read the root README and only enough source/config/test files to support the architecture map. Explore the most important execution path before secondary features.
5. Do not dump whole files into the context. Search for symbols, read focused sections, and record exact file paths and symbol names.

### 2. Build an evidence-backed mental model

Identify, when present:

- what problem the project solves and who/what calls it;
- runtime entry points and request/task lifecycle;
- major modules and their responsibilities;
- data models, persistence, caches and queues;
- external services and configuration boundaries;
- core algorithms / business rules;
- tests, verification and error handling;
- one or more complete end-to-end flows.

Separate confirmed facts from inferences and unknowns. Each key claim in the guide must be supported by a real path, class/function name, test, setting, or documented command. Never invent a module, command, feature, test result, or line range. If unsure, label it `Needs verification` in `open-questions.md`.

### 3. Design the learning order

Create a short dependency-aware curriculum. Start with how to navigate the project and its runtime, then move from foundations to internal components and finally end-to-end flows. Choose the number and names of parts from the actual repository; do not force a fixed number of chapters.

Prefer this general sequence where the architecture supports it:

1. Start here: how to use the guide, project purpose, prerequisites and safe local orientation.
2. Project map and runtime entry points.
3. Only the language/framework concepts needed to read this specific project.
4. Framework request/command/task lifecycle.
5. Core domain/data model and persistence.
6. Retrieval, algorithms or other central processing logic.
7. Orchestration and integration between modules.
8. Background work, external services and configuration.
9. Verification, errors, tests and observability/cost controls.
10. End-to-end traces, debugging exercises and independent explanation.

Adjust ordering to real dependencies. Do not create generic lessons just to fill these categories. Keep modules and lessons small enough to complete in one sitting. Mark prerequisite relationships clearly.

### 4. Create the guide

Always create or maintain these core files:

```text
self-learning-guide/
├── README.md                 # entry page, course map and progress checklist
├── architecture-map.md       # grounded map of modules and relationships
├── execution-flows.md        # important end-to-end code paths
├── glossary.md               # project-specific vocabulary
├── progress.md               # completed / current / next lesson
├── open-questions.md         # uncertain claims and investigation queue
├── 00-start-here/
│   └── README.md
└── 01-.../                   # project-specific numbered modules and lessons
```

Create additional numbered module folders as needed, with one `README.md` per module and lesson files named consistently, for example `01.1-first-request.md`. Do not create empty folders or placeholder lessons that pretend to be complete.

**Token-efficient default (`staged`):** produce the complete course map, all module indexes, architecture map, flow map, glossary and progress file, then write complete detailed lessons for `00-start-here` and the first real learning module. Mark all later lessons as planned in module indexes; do not create empty lesson files. This makes the guide navigable immediately while allowing detailed lessons to be generated just before they are needed.

If the user explicitly asks for a complete course/all lesson files, use **`full` mode**: write the detailed lessons for every planned module in bounded batches, checking every lesson against source evidence. Keep each lesson focused and avoid duplicating the same framework explanation across multiple files.

If the user says `continue`, `next lesson`, or names a module, read `progress.md` plus that module's files and relevant source code only, then generate/update the next required lesson. Update progress after the files are written.

### 5. Follow the course style without copying the reference content

Read `references/teaching-method.md` when drafting course or lesson files. Every module README should state:

- why this module matters;
- what must be understood first;
- the real project paths/symbols involved;
- lessons in recommended order and what each lesson helps the learner understand;
- a completion checkpoint and where to go next.

Every detailed lesson should use the project's actual code and include the sections in `templates/lesson.md`. Reinterpret `Do` as a safe reading/trace/check exercise when the learner should not change application files. Use commands only when they are supported by the repository's own documentation/configuration and clearly label optional execution steps.

The guide must teach the existing repository, not ask the learner to recreate it. Exercises can ask the learner to trace a call, predict a result, find evidence, explain a design choice, or propose a test. Do not require the learner to modify production source just to complete a lesson.

### 6. Validate before finishing

- Check every linked relative path exists or label it as a future/planned lesson.
- Check names of classes, functions, folders, settings, test modules and commands against the repository.
- Ensure the sequence is coherent and prerequisites appear before dependent lessons.
- Ensure instructions do not disclose secrets or reproduce `.env` values; refer to `.env.example` or setting names only.
- Ensure the guide's progress checklist and module indexes agree.
- Keep long source excerpts out of the guide. Explain behavior in your own words and link to the local file/symbol.
- Finish with a concise summary of created/updated files, any incomplete areas, and the next lesson to study.

## Token-efficiency rules

- Do not read every source file. Start with inventory and follow references only for the current concept.
- Prefer one targeted search and one focused source read over repeated broad scans.
- Store reusable facts in `architecture-map.md`, `execution-flows.md` and lesson files; reuse them in future turns.
- Avoid copying root README content. Summarize once and link to the source.
- Do not generate multiple alternative curricula unless asked. Choose one coherent path and explain any uncertainty.
- Avoid unnecessary prose, redundant summaries, repeated quizzes about the same fact, and large copied code blocks.
- Keep `progress.md` concise so continuation uses a small context.

## Important constraints

The Business Management guide is a **format and teaching-method reference only**. Keep its useful structure—numbered progression, lesson map, checklist, prerequisites, practical checkpoints and predictable lesson sections—while adapting all technical content to the current repository. Do not assume the target project is Django or Python; discover its actual stack first.
