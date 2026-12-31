#!/usr/bin/env python3
"""Check a self-learning guide: snippets match source, links work, lessons are complete."""
import argparse
import re
import sys
from pathlib import Path

SECTIONS = ["Read", "Do", "Check", "Line by line", "If it didn't work", "Quiz"]
MARKER = re.compile(r"^<!-- source: (.+):(\d+)-(\d+) -->[ \t]*\n(`{3,})[^\n]*\n(.*?)\n\4[ \t]*$", re.M | re.S)
FENCE = re.compile(r"^(`{3,}).*?^\1[ \t]*$", re.M | re.S)
LINK = re.compile(r"\]\(([^)\s]+)\)")
LESSON = re.compile(r"^\d\d\.\d+-.+\.md$")


def clean(lines):
    return [line.rstrip() for line in lines]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="target repository root")
    root = Path(parser.parse_args().root).resolve()
    guide = root / "self-learning-guide"
    if not guide.is_dir():
        print(f"ERROR: {guide} not found")
        return 1

    errors, lessons, snippets = [], 0, 0
    for page in sorted(guide.rglob("*.md")):
        text = page.read_text(encoding="utf-8").replace("\r\n", "\n")
        name = page.relative_to(root).as_posix()

        matches = list(MARKER.finditer(text))
        if len(matches) != len(re.findall(r"^<!-- source:", text, re.M)):
            errors.append(f"{name}: a source marker is malformed or has no code block")
        for match in matches:
            rel, start, end, code = match[1], int(match[2]), int(match[3]), match[5]
            source = (root / rel).resolve()
            snippets += 1
            if root not in source.parents or source.name.startswith(".env") or not source.is_file():
                errors.append(f"{name}: bad source path {rel}")
                continue
            lines = source.read_text(encoding="utf-8", errors="replace").splitlines()
            if not 1 <= start <= end <= len(lines) or clean(lines[start - 1:end]) != clean(code.split("\n")):
                errors.append(f"{name}: snippet does not match {rel}:{start}-{end}")

        prose = FENCE.sub("", text)
        for link in LINK.findall(prose):
            target = link.split("#")[0]
            if target and ":" not in target and not (page.parent / target).exists():
                errors.append(f"{name}: broken link {link}")

        if LESSON.match(page.name):
            lessons += 1
            headings = re.findall(r"^## (.+?)\s*$", prose, re.M)
            for section in SECTIONS:
                if section not in headings:
                    errors.append(f"{name}: missing section '{section}'")

    if not lessons:
        errors.append("no lesson files found (expected names like 01.1-topic.md)")
    for error in errors:
        print("ERROR:", error)
    print(f"{lessons} lessons, {snippets} snippets checked, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
