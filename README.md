# Repo Self-Learning Guide

**Turn an unfamiliar codebase into a step-by-step learning course with an Antigravity skill.**

Reading a GitHub project can be difficult even when you know the programming language. Architecture, business logic, framework conventions, external services, and unfamiliar concepts are often spread across many files. This project aims to make that learning process more structured.

The idea is simple: open a repository on your local machine, invoke this skill in **Google Antigravity**, and generate a project-specific `self-learning-guide/` folder that helps you understand how the existing project works, one lesson at a time.

> **Status: early version — feedback and criticism are welcome.** I want to improve the skill based on real use, especially where its lessons are unclear, inaccurate, too long, or missing important parts of a codebase.

## The problem this tries to solve

When exploring an unfamiliar repository, a learner may struggle to answer questions such as:

- What does this project do, and how does it start?
- How are its folders, modules, and components connected?
- Where is a particular business rule implemented?
- What happens from the moment a request or event enters the system until it produces a result?
- Why does this project use a framework, database, queue, cache, or design pattern?
- Which concepts should I learn first, and how do I check that I have understood them?

A typical file-by-file explanation may describe individual files without teaching how the whole system works. This skill aims to connect the concepts to the **actual codebase and its real workflows**.

## How it works

1. Open the target project as a **local folder** in Antigravity. Clone the GitHub repository first if you have not already done so.
2. Invoke the installed skill.
3. The skill inspects relevant project files, documentation, configuration, tests, and entry points. It creates a learning roadmap that fits the repository rather than forcing every project into the same template.
4. Open `self-learning-guide/README.md` and follow the course in order. Use the progress checklist to resume later.

The default learning mode focuses on understanding the **existing implementation**. Rebuilding a small version of the project can be included as an optional exercise when it is useful, but it is not required.

## What the generated guide may contain

The exact contents depend on the target repository. The intended output can include:

```text
self-learning-guide/
├── README.md                 # Start here: project overview and course roadmap
├── 00-start-here/             # How to use the guide and begin learning
├── 01-.../                    # Numbered, project-specific learning modules
├── glossary.md                # Concepts and terms used in this repository
├── progress.md                # Checklist for tracking learning progress
├── architecture-map.md         # Optional: major components and relationships
├── business-flows.md           # Optional: important end-to-end workflows
├── open-questions.md           # Optional: uncertain or unverified findings
└── tools/
    └── check_guide.py          # Checks supported source excerpts and local links
```

These are intended outputs, not a promise that every repository will need every file.

## Learning approach

The guide is intended to behave more like a practical course than a generated documentation dump.

- **Understand the problem first.** Learn what the application does before studying its implementation details.
- **Learn concepts in context.** Explain a technology or design pattern when it becomes relevant to a real workflow.
- **Follow an end-to-end path.** Trace a representative request, event, or user action through the code and its effects.
- **Use a repeatable lesson structure.** Depending on the topic, lessons can include `Read`, `Do`, `Check`, `Line by line`, `If it didn't work`, and `Quiz` sections.
- **Use evidence.** Repository-specific explanations should point to source paths, symbols, tests, or configuration. Unverified conclusions should be marked as inferences or open questions.
- **Practise, don't just read.** Small prediction questions, code-tracing tasks, and debugging exercises should help learners test their understanding.
- **Keep the scope manageable.** For a large repository, focus first on a few important workflows rather than pretending to explain every file.
- **Preserve the project.** The skill should start with read-only analysis and limit generated changes to the learning-guide directory unless the user explicitly authorizes otherwise.

## Installation in Antigravity

These instructions are for Windows. Check the [official Antigravity Skills documentation](https://antigravity.google/docs/skills/) if the supported location or interface changes.

1. Download or clone this repository and locate the skill folder containing `SKILL.md`.
2. Copy that folder into:

   ```text
   %USERPROFILE%\.gemini\config\skills\repo-self-learning-guide\
   ```

   Make sure `SKILL.md` is directly inside the final `repo-self-learning-guide` folder. Create parent directories if necessary.
3. Reopen Antigravity or refresh its customizations.
4. Open the **local repository** you want to study.
5. Invoke the skill:

   ```text
   /repo-self-learning-guide
   ```

   Alternatively, ask Antigravity: `Generate a self-learning guide for this repository.`
6. Start with `self-learning-guide/README.md` in the target project.

## Optional helper scripts

The skill package includes lightweight Python helper scripts that use the standard library:

- `scripts/repo_inventory.py --root .` creates a bounded file inventory to help with initial reconnaissance.
- `scripts/check_guide.py --root . --guide self-learning-guide` checks supported source-excerpt markers and detected local Markdown links.

Run them from the appropriate directory, adjusting paths for your setup. They are aids, not proof that the guide is correct.

## Known limitations

This project is an experiment, and it needs real-world testing. In particular:

- AI can misunderstand architecture, business rules, or call relationships. Source references make claims easier to verify but do not guarantee correctness.
- Static inspection may not reveal runtime behavior, dynamic imports, environment-specific configuration, or behavior hidden behind external services.
- Large monorepos may require a narrower scope or several passes.
- The guide cannot guarantee that a learner will understand every line of a project. It should state what it covers, what remains uncertain, and what the learner should explore next.
- The helper validator checks selected structural details, not the quality or truth of every explanation. Review a representative lesson manually.

Please report these failures as well as successes. Discovering where the skill falls short is part of the purpose of sharing it.

## I would especially appreciate your feedback

**Please review the approach and the generated guide, then suggest what should be improved.** Critical feedback is welcome.

Some questions that would help:

1. **Learning quality:** Would this guide help a beginner understand the project, or does it still assume too much prior knowledge?
2. **Architecture:** What should it do differently to explain component relationships and real business logic accurately?
3. **Lesson format:** Are the `Read / Do / Check / Line by line / If it didn't work / Quiz` sections useful? What is missing or unnecessary?
4. **Scope and length:** How should the skill decide what to teach first and avoid generating an overwhelming amount of material?
5. **Verification:** What checks would make you more confident that explanations and code references match the repository?
6. **Practical usability:** Did installation and invocation work in Antigravity? Where did the workflow feel confusing?
7. **Next priorities:** Which improvement would matter most: better diagrams, interactive quizzes, more reliable code tracing, framework-specific lessons, progress tracking, or something else?

When opening an issue, please include the repository type and a short example of what was inaccurate, confusing, missing, or particularly useful. Do not include secrets, tokens, private source code, or sensitive project data. If possible, share the generated guide or a minimal reproducible example.

## Project goal

The goal is not to generate the longest guide. It is to help a learner gradually become able to explain a project's architecture, trace important workflows, understand unfamiliar concepts in context, and navigate the code independently.

If you try the skill, I would appreciate honest feedback on **what works, what fails, and what to optimize next**.
