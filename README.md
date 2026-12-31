# Repo Self-Learning Guide Builder

An Antigravity skill that turns a cloned repository into a step-by-step course in `self-learning-guide/`, so a beginner can understand the existing code.

Teaching style inspired by [business-management](https://github.com/Soumo31428/business-management/tree/main/self-learning-guide).

## Install on Windows

1. Copy this whole folder to `%USERPROFILE%\.gemini\config\skills\repo-self-learning-guide\`
   (or, for one project, `.agents/skills/repo-self-learning-guide/`).
2. Check that `SKILL.md` is directly inside it.
3. Reload Antigravity, open the cloned project and invoke the skill.

## Use

- `/repo-self-learning-guide I know basic Python. Create the guide for this project.`
- `next lesson`
- `check my explanation: ...`
- `Create the complete guide (full mode).`

## Verify a guide

    python <skill-folder>/scripts/check_guide.py --root <project-folder>

It checks copied snippets, relative links and lesson sections. It does not check that the explanations are correct.
