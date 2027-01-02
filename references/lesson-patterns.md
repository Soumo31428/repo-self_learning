# Lesson Patterns, Teaching Craft, and Templates

Load this reference during Phase 2 and Phase 3 when designing and writing `self-learning-guide/`. Adapt part counts, terminology, and depth to the target repository's actual architecture.

## 1. Teaching Craft and Writing Rules

- **Course, not encyclopedia**: Every lesson prepares the learner for the next one so they can study independently without repeatedly asking an AI what to read next.
- **Plain English, natural tone, second person ("you")**: Write like a helpful teammate explaining the repo aloud. Use short paragraphs, everyday words ("uses", "checks", "runs", "saves"), and clear imperative steps. Introduce every unfamiliar term and acronym before depending on it.
- **Analogies with boundaries**: Use everyday analogies and small hand-worked numbers to build intuition, and briefly state where an analogy stops being accurate so simplicity never becomes inaccuracy.
- **No dismissive filler**: Avoid vague claims like *"simple"*, *"easy"*, or *"just"*. Be direct about tricky concepts (concurrency, security, data integrity, error handling) and honest about uncertainty.
- **Show how *this* repo implements each concept**: Prefer real repo requests, payloads, helpers, and tests over standalone toy demos. For core concepts where this repo follows a specific convention or differs from typical tutorials, add a short **How this repo uses `<Concept>`** callout (usual tutorial pattern vs. this repo vs. why + exact file paths).
- **Quote core files directly**: Give models, views, services, selectors, serializers, representative tests, and key build/CI files verbatim `<!-- source: path:start-end -->` excerpts rather than only mentioning them by path in a table. Clearly distinguish real repository code from illustrative snippets and learner exercises.
- **Anti-patterns to avoid**: Empty/placeholder lessons (`TODO`/`TBD`), stiff formal prose, generic language tutorials detached from the repo, toy demos when a small real repo example fits, dumping entire long files without splitting into logical pieces, line-by-line notes that only restate syntax instead of explaining *why*, commands without a working directory, fabricated outputs, or quiz answers shown right beneath each question.

## 2. Directory Layout

```text
self-learning-guide/
├── README.md                          # Start-here overview, roadmap table, progress checklist
├── glossary.md                        # A-Z plain-English glossary with (part.lesson) & repo example
├── troubleshooting.md                 # Optional: recurring error index linking back to lessons
├── 00-start-here/
│   ├── README.md
│   ├── 01-how-this-guide-works.md
│   └── 02-setup-and-project-map.md
├── 01-<foundations-or-arch>/
│   ├── README.md
│   └── 01-<lesson-slug>.md
├── NN-<final-part>/
│   └── README.md
└── appendices/                        # Recommended for medium/large repos
    ├── repository-map.md              # Architecture, components, boundaries, verified evidence
    └── end-to-end-walkthrough.md      # One real request/command/job traced start to finish
```

Use two-digit prefixes (`00-`, `01-`, `02-`) for part folders and lesson files so directory listings sort in study order.

## 3. Root `self-learning-guide/README.md`

Include these sections in order:
1. **Title & start-here callout**: `# <Project Name>: A Self-Learning Guide` followed by `**Start here. Read this page first.**` and what the learner will understand by the end.
2. **What this project does**: Concrete, jargon-free explanation grounded in inspected files.
3. **How to use this guide**: Study in order, overview of the six recurring lesson sections, encourage running/inspecting code directly and reading errors calmly, link to `glossary.md` (and `appendices/` if created).
4. **The map**: Markdown table `| Part | Folder | What you learn | Estimated time |` linking each part's `README.md`.
5. **Verification & limitations note (when applicable)**: State transparently if any runtime, database, or external service could not be verified locally.
6. **Your checklist**: Markdown checkboxes (`- [ ] Part 0: ...`) matching the roadmap table.
7. **Next step**: Bold link directly to `00-start-here/README.md`.

## 4. Part `NN-<slug>/README.md`

Include:
- Title: `# Part N · <Part Title>`
- Metadata: `**Time:** about <estimate> · **Before this:** <prerequisite part links or "nothing">`
- Learning outcomes (2–4 concise bullets or sentences stating what the learner can explain/verify afterward).
- Lesson table: `| # | Lesson | Focus |` with relative links to every lesson in the part.
- Closing navigation linking back to `../README.md` and forward to the next part's `README.md` (or noting that this is the final part).

## 5. Standard Six-Part Lesson Template

```markdown
# <Part>.<Lesson> · <Lesson Title>

**Time:** <realistic minutes> · **Before this:** [<prev>](<relative-link>) · **Part:** [Part <N>](README.md)

**You will learn:**
- <concrete objective 1>
- <concrete objective 2>

## Read

Explain the concept in plain English:
- Define unfamiliar terms before using them and add them to `glossary.md`.
- Explain why this component exists in this repository and how it connects to neighboring parts.
- Use a relatable analogy (noting its limits), small flow diagram, or hand-worked example before code.

## Do

1. State the working directory (for example, repository root).
2. Clearly distinguish **existing repository code**, **illustrative examples**, and **learner exercises**.
3. Immediately above every verbatim excerpt from the repository, place a source marker on its own line:

<!-- source: relative/path/to/file.ext:1-25 -->
```<lang>
<exact lines 1 through 25 from relative/path/to/file.ext>
```

4. Split long files into numbered logical pieces with separate source markers rather than dumping unbroken walls of code.
5. Prefer read-only inspection, tests, or isolated scratch commands; if an exercise asks the learner to modify code, prefer a temporary reversible change or scratch copy.

## Check

- Describe the observable outcome. Show exact output only when verified; otherwise describe the pattern to look for and note that the command was not run locally.
- Where safe and reversible, include a **Try breaking it on purpose** prompt (temporarily disable one guard or pass an invalid input, observe the failure, then restore it) to prove why the check exists.

## Line by line

Group related lines where helpful and explain *why* they exist, what would break without them, and how they connect to the wider system:

- **Lines 1–4** · ...
- **Line 7** · ...

## If it didn't work

| You see | It means | Fix |
|---|---|---|
| `<realistic error or symptom>` | `<likely cause>` | `<concrete fix and how to re-check>` |

## Quiz

1. <Conceptual "why" question>
2. <Code-tracing or "what happens if" question grounded in repository code>
3. <Application or architecture connection question>

---

**Previous:** [<prev>](<link>) · **Next:** [<next>](<link>)

<details><summary>Quiz answers</summary>

1. <Clear explanation, not just a one-word key.>
2. <Clear explanation.>
3. <Clear explanation.>

</details>
```

### Adapting or Omitting Sections

- Omit `Line by line` or `If it didn't work` only when a lesson genuinely has no code walkthrough or runnable step (such as an orientation or pure architecture lesson). Include `<!-- section-note: omitted <section> because <reason> -->` so automated checks recognize the intentional adaptation. Never omit `Quiz`.
- Include at least one independent tracing, testing, or small extension challenge in capstone or end-of-part lessons that teaches learners how to verify their own solution.

## 6. Glossary, Troubleshooting Index, and Appendices

- **`glossary.md`**: Alphabetical table `| Term | Plain-English meaning | First lesson | Repository example |` containing only terms used in the guide.
- **`troubleshooting.md`** *(optional)*: Create when multiple lessons share recurring environment or setup errors; index symptoms to causes, fixes, and lesson links.
- **`appendices/repository-map.md`**: Concise architecture summary listing major components, entry points, data flow, external boundaries, a **Concept -> How this repo implements it** table (`Concept | Usual tutorial pattern | How this repo does it | Where to look`), and verified file/line evidence.
- **`appendices/end-to-end-walkthrough.md`**: Traces one real user action, HTTP request, CLI command, or background job from entry point through domain logic and persistence/output, including error paths.

## 7. Sizing and Staging Matrix

| Repository Size | Typical Scope | Generation Strategy |
|---|---|---|
| **Small** (~5–20 source files) | 3–5 parts, 8–18 lessons | Generate the complete guide in one pass, then validate. |
| **Medium** (~20–80 source files) | 5–8 parts, 18–35 lessons + appendices | Map architecture first; generate part by part; validate at completion. |
| **Large / Monorepo** (80+ source files or multiple services) | 8+ parts + appendices | Stage 1: Root roadmap, `00-start-here/`, architecture/core-flow part, `appendices/repository-map.md`. Stage 2+: Generate remaining subsystem parts in batches with an explicit coverage report so no major subsystem is silently dropped. |
