#!/usr/bin/env python3
"""Validate a generated self-learning-guide/ against its host repository.

Checks performed (using Python standard library only):
1. Required navigation files exist (README.md, 00-start-here/README.md, glossary.md).
2. Internal relative Markdown links resolve to existing files.
3. Source-grounded code blocks marked with `<!-- source: path:start-end -->`
   match the exact 1-based inclusive line range in the host repository.
4. Lesson files follow the six-part structure (unless marked with an intentional
   `<!-- section-note: ... -->` comment) and place quiz answers in a separate
   section or collapsible `<details>` block at the end.
5. No unfinished placeholder tokens (TODO, TBD, FIXME) remain outside code blocks.
6. Generated guide files do not expose obvious secret/credential patterns.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

SOURCE_MARKER_RE = re.compile(
    r"<!--\s*source:\s*(?P<file>[^:\s][^:]*?):(?P<start>\d+)-(?P<end>\d+)\s*-->\s*\n"
    r"```[^\n]*\n(?P<code>.*?)\n```",
    re.DOTALL,
)

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
SECTION_NOTE_RE = re.compile(r"<!--\s*section-note:\s*(.+?)\s*-->", re.IGNORECASE)
LESSON_FILE_RE = re.compile(r"^\d{2}-.+\.md$")
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD|FIXME)\b")

REQUIRED_SECTIONS = [
    "read",
    "do",
    "check",
    "line by line",
    "if it didn't work",
    "quiz",
]

SECRET_PATTERNS = [
    ("Private key block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("AWS access key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub personal access token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b")),
    ("Generic bearer/sk token", re.compile(r"\bsk-[A-Za-z0-9]{24,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b")),
]


def normalize_heading(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower()).replace("\u2019", "'")


def strip_fenced_code(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def check_required_files(guide_dir: Path) -> list[str]:
    errors: list[str] = []
    for rel in ("README.md", "glossary.md", "00-start-here/README.md"):
        if not (guide_dir / rel).is_file():
            errors.append(f"Missing required navigation file: {rel}")
    return errors


def check_links(md_files: list[Path], guide_dir: Path) -> tuple[int, list[str]]:
    checked = 0
    errors: list[str] = []
    for md_file in md_files:
        text = strip_fenced_code(md_file.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(text):
            raw_target = match.group(1).strip()
            if (
                not raw_target
                or raw_target.startswith("#")
                or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", raw_target)
            ):
                continue
            target_path = unquote(raw_target.split("#", 1)[0].split("?", 1)[0])
            if not target_path:
                continue
            checked += 1
            resolved = (md_file.parent / target_path).resolve()
            if not resolved.exists():
                rel_src = md_file.relative_to(guide_dir)
                errors.append(f"Broken link in {rel_src}: {raw_target}")
    return checked, errors


def check_source_blocks(
    md_files: list[Path], repo_root: Path, guide_dir: Path
) -> tuple[int, list[str]]:
    checked = 0
    errors: list[str] = []
    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        rel_md = md_file.relative_to(guide_dir)
        for match in SOURCE_MARKER_RE.finditer(text):
            checked += 1
            rel_source = match.group("file").strip()
            start = int(match.group("start"))
            end = int(match.group("end"))
            code = match.group("code")
            source_path = (repo_root / rel_source).resolve()

            try:
                source_path.relative_to(repo_root.resolve())
            except ValueError:
                errors.append(
                    f"Source path escapes repository root in {rel_md}: {rel_source}"
                )
                continue

            if not source_path.is_file():
                errors.append(
                    f"Source file not found for {rel_md} -> {rel_source}:{start}-{end}"
                )
                continue

            lines = source_path.read_text(encoding="utf-8").splitlines()
            if start < 1 or end < start or end > len(lines):
                errors.append(
                    f"Invalid line range for {rel_md} -> {rel_source}:{start}-{end} "
                    f"(file has {len(lines)} lines)"
                )
                continue

            actual = "\n".join(lines[start - 1 : end])
            if actual != code:
                errors.append(
                    f"Code mismatch in {rel_md} -> {rel_source}:{start}-{end}"
                )
    return checked, errors


def check_lesson_structure(
    md_files: list[Path], guide_dir: Path
) -> tuple[int, list[str], list[str]]:
    lessons_checked = 0
    errors: list[str] = []
    warnings: list[str] = []

    for md_file in md_files:
        if not LESSON_FILE_RE.match(md_file.name):
            continue
        lessons_checked += 1
        rel_md = md_file.relative_to(guide_dir)
        raw_text = md_file.read_text(encoding="utf-8")
        no_code = strip_fenced_code(raw_text)
        headings = [normalize_heading(m.group(1)) for m in HEADING_RE.finditer(no_code)]
        has_note = bool(SECTION_NOTE_RE.search(raw_text))

        missing = [sec for sec in REQUIRED_SECTIONS if sec not in headings]
        if missing:
            if has_note and "quiz" not in missing:
                warnings.append(
                    f"{rel_md}: omitted {missing} (documented via section-note)"
                )
            else:
                errors.append(
                    f"{rel_md}: missing required lesson section(s): {', '.join(missing)}"
                )

        if "quiz" in headings:
            lower = raw_text.lower()
            quiz_pos = lower.find("## quiz")
            answer_positions = [
                lower.find("<details>"),
                lower.find("## quiz answers"),
                lower.find("### quiz answers"),
            ]
            answer_pos = max(answer_positions)
            if answer_pos == -1 or answer_pos < quiz_pos:
                errors.append(
                    f"{rel_md}: quiz answers must appear in a separate section/details block after ## Quiz"
                )
    return lessons_checked, errors, warnings


def check_placeholders(md_files: list[Path], guide_dir: Path) -> list[str]:
    errors: list[str] = []
    for md_file in md_files:
        no_code = strip_fenced_code(md_file.read_text(encoding="utf-8"))
        match = PLACEHOLDER_RE.search(no_code)
        if match:
            rel_md = md_file.relative_to(guide_dir)
            errors.append(f"Unfinished placeholder '{match.group(0)}' found in {rel_md}")
    return errors


def check_secrets(md_files: list[Path], guide_dir: Path) -> list[str]:
    errors: list[str] = []
    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        rel_md = md_file.relative_to(guide_dir)
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(f"Potential secret detected ({label}) in {rel_md}")
    return errors


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate a generated self-learning-guide/ against its repository."
    )
    parser.add_argument(
        "--repo",
        default=".",
        help="Path to the target repository root (default: current directory).",
    )
    parser.add_argument(
        "--guide",
        default="self-learning-guide",
        help="Guide directory path relative to --repo or absolute (default: self-learning-guide).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    repo_root = Path(args.repo).resolve()
    guide_arg = Path(args.guide)
    guide_dir = (
        guide_arg.resolve() if guide_arg.is_absolute() else (repo_root / guide_arg).resolve()
    )

    if not guide_dir.is_dir():
        print(f"ERROR: Guide directory not found: {guide_dir}", file=sys.stderr)
        return 2

    md_files = sorted(guide_dir.rglob("*.md"))
    if not md_files:
        print(f"ERROR: No Markdown files found under {guide_dir}", file=sys.stderr)
        return 2

    errors: list[str] = []
    warnings: list[str] = []

    errors.extend(check_required_files(guide_dir))
    links_checked, link_errors = check_links(md_files, guide_dir)
    errors.extend(link_errors)

    blocks_checked, source_errors = check_source_blocks(md_files, repo_root, guide_dir)
    errors.extend(source_errors)

    lessons_checked, struct_errors, struct_warnings = check_lesson_structure(
        md_files, guide_dir
    )
    errors.extend(struct_errors)
    warnings.extend(struct_warnings)

    errors.extend(check_placeholders(md_files, guide_dir))
    errors.extend(check_secrets(md_files, guide_dir))

    print(f"Validated guide: {guide_dir}")
    print(
        f"Summary: {len(md_files)} markdown files, {lessons_checked} lessons, "
        f"{links_checked} internal links, {blocks_checked} source-marked code blocks."
    )
    for warning in warnings:
        print(f"WARN:  {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"FAILED with {len(errors)} error(s).")
        return 1
    print("PASSED: all checks succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
