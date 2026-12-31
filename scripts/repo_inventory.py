#!/usr/bin/env python3
"""Create a compact, read-only inventory of a software repository for an AI tutor.

Uses only the Python standard library. Does not execute or import project code.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from pathlib import Path
from typing import Any

SKIP_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv", "env", "node_modules",
    "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache", ".tox",
    "dist", "build", "coverage", "htmlcov", "site-packages", "vendor",
    "target", ".next", ".nuxt", "out", "tmp", "temp",
}
IMPORTANT_NAMES = {
    "README.md", "README.rst", "README", "pyproject.toml", "requirements.txt",
    "requirements-dev.txt", "Pipfile", "setup.py", "setup.cfg", "package.json",
    "pnpm-workspace.yaml", "Cargo.toml", "go.mod", "pom.xml", "build.gradle",
    "Gemfile", "composer.json", "Dockerfile", "docker-compose.yml",
    "compose.yml", "Makefile", "justfile", "pytest.ini", "tox.ini",
    "manage.py", "wsgi.py", "asgi.py", "Procfile", "AGENTS.md", "GEMINI.md",
    ".env.example", ".env.sample", ".gitignore",
}
SECRETISH_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519"}


def git_value(root: Path, *args: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", "-C", str(root), *args],
            check=True, capture_output=True, text=True, timeout=2,
        )
        value = result.stdout.strip()
        return value or None
    except (OSError, subprocess.SubprocessError):
        return None


def is_secretish(path: Path) -> bool:
    name = path.name.lower()
    return name in SECRETISH_NAMES or (name.startswith(".env.") and name not in {".env.example", ".env.sample"})


def walk_files(root: Path, max_depth: int, max_files: int) -> tuple[list[str], list[str]]:
    files: list[str] = []
    directories: list[str] = []
    for current, dirs, names in os.walk(root):
        current_path = Path(current)
        rel_dir = current_path.relative_to(root)
        depth = 0 if str(rel_dir) == "." else len(rel_dir.parts)
        useful_hidden_dirs = {".github", ".agents", ".agent", ".vscode", ".devcontainer"}
        dirs[:] = sorted(
            d for d in dirs
            if d not in SKIP_DIRS and (not d.startswith(".") or d in useful_hidden_dirs)
        )
        if depth >= max_depth:
            dirs[:] = []
        for d in dirs:
            rel = (current_path / d).relative_to(root).as_posix()
            directories.append(rel + "/")
        for name in sorted(names):
            path = current_path / name
            if is_secretish(path):
                continue
            if path.suffix.lower() in {".pyc", ".pyo", ".so", ".dll", ".exe", ".bin", ".pdf", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".zip", ".sqlite3"}:
                continue
            rel = path.relative_to(root).as_posix()
            files.append(rel)
            if len(files) >= max_files:
                return sorted(set(files)), sorted(set(directories))
    return sorted(set(files)), sorted(set(directories))


def read_excerpt(path: Path, max_chars: int) -> str | None:
    if not path.is_file() or is_secretish(path):
        return None
    try:
        # Decode only known text files and cap the content returned to avoid huge prompts.
        raw = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    raw = re.sub(r"\n{3,}", "\n\n", raw).strip()
    return raw[:max_chars] + ("\n...[truncated]" if len(raw) > max_chars else "")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Repository root (default: current directory)")
    parser.add_argument("--max-depth", type=int, default=6, help="Maximum directory depth to inventory")
    parser.add_argument("--max-files", type=int, default=300, help="Maximum file paths in output")
    parser.add_argument("--excerpt-chars", type=int, default=1600, help="Maximum characters per key-doc excerpt")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        parser.error(f"--root must be an existing directory: {root}")

    files, directories = walk_files(root, max(1, args.max_depth), max(1, args.max_files))
    key_docs: dict[str, str] = {}
    for rel in files:
        if Path(rel).name in IMPORTANT_NAMES:
            # Keep output small: the README gets more context than config manifests.
            budget = min(args.excerpt_chars, 2800 if Path(rel).name.lower().startswith("readme") else 1200)
            excerpt = read_excerpt(root / rel, budget)
            if excerpt:
                key_docs[rel] = excerpt
            if len(key_docs) >= 10:
                break

    language_counts: dict[str, int] = {}
    for rel in files:
        suffix = Path(rel).suffix.lower()
        if suffix:
            language_counts[suffix] = language_counts.get(suffix, 0) + 1

    result: dict[str, Any] = {
        "root": str(root),
        "git": {
            "branch": git_value(root, "branch", "--show-current"),
            "commit": git_value(root, "rev-parse", "--short", "HEAD"),
            "status_summary": git_value(root, "status", "--short"),
        },
        "counts": {"files_listed": len(files), "directories_listed": len(directories), "file_limit": args.max_files},
        "top_level": sorted(p.name + ("/" if p.is_dir() else "") for p in root.iterdir() if p.name not in SKIP_DIRS and not is_secretish(p)),
        "directories": directories,
        "files": files,
        "extension_counts": dict(sorted(language_counts.items(), key=lambda x: (-x[1], x[0]))),
        "key_document_excerpts": key_docs,
        "notice": "Read-only inventory only; this script does not execute project code or read local .env secrets. File listing may be truncated by the configured limit.",
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
