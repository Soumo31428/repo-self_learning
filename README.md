# Repo Self-Learning Guide Builder

A reusable Antigravity skill that creates a **complete** `self-learning-guide/` for the local project. It inspects the actual codebase and writes a prerequisite-aware course that teaches the existing architecture, important components, and end-to-end execution flows.

## Install on Windows

1. Extract this package.
2. Copy the package contents into:

   `%USERPROFILE%\.gemini\config\skills\repo-self-learning-guide\`

3. Confirm `SKILL.md` is directly inside that folder.
4. Reload Antigravity if needed.
5. Open a project directory and invoke `/repo-self-learning-guide`.

For a workspace-only installation, put the skill folder inside `.agents/skills/repo-self-learning-guide/` in the target project.

## Example command

`/repo-self-learning-guide Create the complete self-learning guide for this local project in ./self-learning-guide/. Inspect the real code, create the prerequisite-aware module sequence, fully write every lesson, and validate all source references. Use the named style reference in SKILL.md only; do not fetch external references. Do not leave planned lessons or placeholders. Do not install dependencies, execute project code, inspect secrets, or modify application files. Preserve existing guide content.`

## Design

- Complete guide generation is the default, not staged generation.
- A compact local inventory and targeted source inspection reduce unnecessary model context.
- Course order and module count adapt to the size, stack, and workflows of the project.
- Every lesson is practical and grounded in verified local source, symbols, and tests.
- The guide documents existing code rather than requiring a from-scratch rebuild.
