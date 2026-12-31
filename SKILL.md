---
name: repo-self-learning-guide
description: Builds a complete, project-specific self-learning course for the local codebase in self-learning-guide/. Use when the user wants to understand, study, debug, or contribute to an unfamiliar project.
---

# Repository Self-Learning Guide

## Goal

Create a **complete, usable self-learning course** in `self-learning-guide/` for the project in the current workspace. Teach how the existing code actually works, based on its source files, configuration, tests, and end-to-end flows. Do not make a from-scratch rebuild course unless requested.

## Style reference and code syntax example

- **Style reference:** Business Management self-learning guide.
- **Code syntax example:** Business Management self-learning guide.

Use these names only. Do not include repository links, fetch external reference material, or reproduce its project-specific content. Apply its ordered, hands-on course style while deriving all technical content from the local project.

## Required workflow

1. **Locate and inventory the project.** Identify the correct workspace root, whether or not it is a Git repository. Inspect its README, manifests, directory map, configuration examples, entry points, routes/commands, tests, and existing developer documentation. Use the bundled read-only inventory script when available. Skip dependencies, generated files, caches, build outputs, vendored code, and secrets.

2. **Trace real behavior before writing lessons.** Find the main entry point and follow important paths through the code. Identify relevant architecture, major components, data structures, persistence, external services, background jobs, errors, tests, and operational workflow as applicable. Use targeted searches and small excerpts; never dump or read every source file without a reason. For large repositories, cover the principal applications and critical user-facing workflows, not every utility file.

3. **Design a prerequisite-aware curriculum.** Begin with orientation and essential concepts, then explain components in the order a learner needs them, and finish with integrated end-to-end traces, testing/debugging, and contribution workflow where relevant. Adapt modules to the actual stack and project purpose. Do not force irrelevant topics or duplicate concepts just to increase course length.

4. **Write the entire course in this run.** Do not stop after a roadmap, starter module, outline, or a few sample lessons. Create all planned modules and fully write every lesson needed to understand the main architecture and important workflows. If work is substantial, write files in small batches, track completion locally, and continue until all modules and lessons are complete. Do not leave `planned`, `TODO`, empty lesson files, or “generate this later” placeholders, except for genuine unresolved project questions recorded in `open-questions.md`.

5. **Validate and finish.** Verify every mentioned path, symbol, setting, test, command, prerequisite, and lesson link against the local repository or guide. Check course order, progress checklists, and lesson completeness. Mark only genuinely uncertain behavior as uncertain; do not invent code behavior or claim commands/tests were run unless they were actually run.

## Required output

Create or update `self-learning-guide/` with these files, adapting the module count and names to the project:

- `README.md` — what the course teaches, prerequisites, numbered course map, lesson checklist, and how to use the guide.
- `architecture-map.md` — major components and their responsibilities with verified source references.
- `execution-flows.md` — key request, command, event, or job flows from start to finish.
- `glossary.md` — project-specific terms, abbreviations, and concepts.
- `progress.md` — checkboxes for every module/lesson and a short continuation note.
- `open-questions.md` — only questions that could not be verified from available code or documentation.
- `00-start-here/` — project purpose, setup concepts, repository map, and the first safe walkthrough.
- Numbered module folders (`01-...`, `02-...`, etc.) with a module `README.md` and complete, ordered lesson files.

For small projects, keep the guide compact. For complex or multi-service projects, include enough modules to cover the major subsystems and critical flows. Prefer a small set of complete, focused lessons over many shallow ones. The full guide need not explain every line of every file; it must teach the architecture and the code paths a learner needs to understand the project.

## Lesson format

Each lesson must be self-contained enough to study independently after its stated prerequisites and contain:

1. **Goal** — what the learner will understand.
2. **Prerequisites** — specific earlier lessons or concepts.
3. **Read** — exact local paths and symbols to inspect, and what to look for.
4. **Do/Trace** — a small, practical exercise such as tracing a request, predicting a branch, following data, or reading a test.
5. **Walkthrough** — explain the real code path in a logical sequence, using actual symbol names and concise excerpts only when helpful.
6. **Check** — the expected observation or a way to verify understanding.
7. **If stuck** — common confusion and where to look next.
8. **Quiz and answers** — two to four focused questions with answers after the questions.
9. **Completion check** — a clear statement of what the learner should now be able to explain or trace.

Use plain language and define jargon when first needed. Prefer real code, tests, and observed behavior over generic theory. Clearly label simplified illustrations. Never present invented examples as though they exist in the repository.

## Token-efficient execution

- Use the inventory script and local search tools for discovery; reserve model analysis for interpretation.
- Inspect only the source sections needed to verify each concept and flow.
- Reuse verified notes from the guide instead of repeatedly re-analyzing unchanged areas.
- Keep explanations focused, avoid repeated introductions and duplicate code excerpts, and generate no giant source dumps.
- Completeness is mandatory; token efficiency means concise lessons and targeted inspection, not omitting major modules or leaving unfinished work.

## Safety and preservation

Documentation-only by default. Do not install dependencies, start services, run migrations, execute project code, make network calls, inspect secret values, or modify application files. You may describe safe commands the learner can choose to run, but state clearly when they have not been tested. Use setting names and example environment files, never secret values.

If `self-learning-guide/` already exists, inspect it first. Preserve useful content and user edits, correct stale material carefully, and fill missing sections without overwriting files blindly. Do not create a duplicate nested guide if the current workspace is already the guide folder; locate its parent project or explain the target-root issue in the final report.

## Completion report

After creating the complete guide, give a concise report of the course structure, key flows covered, validation performed, any unresolved questions, and the first lesson to study. Do not report the work as complete while required lesson files remain unwritten.
