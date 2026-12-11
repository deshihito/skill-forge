#!/usr/bin/env python3
"""Deterministic checker for an agent skill folder.

Usage:
  python3 check_skill.py <skill_folder> [--banned-names <file>]

Checks, with no judgment involved:
  - SKILL.md and skill.yaml exist
  - skill.yaml parses, its name matches the folder name, and its
    description is at most 1024 characters
  - SKILL.md is at most 500 lines and has a section that tells the reader
    how to find more capabilities (a Finding more capabilities section,
    or an Available connectors section kept for compatibility)
  - every references/<file> linked from SKILL.md exists on disk
  - no secret shaped value appears in any text file in the folder
  - no banned instance name appears outside an example section when a
    banned names file is given with --banned-names or when the folder
    holds a banned-names.txt file (one name per line in both cases)

Exit code 0 means every check passed. Errors print one per line.
"""
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    re.compile(r"(?i)(api[_-]?key|secret|password|passwd|token)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
]


def parse_simple_yaml(text):
    data = {}
    for line in text.splitlines():
        if not line.strip() or line.startswith((" ", "-")) or line.lstrip().startswith("#"):
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def main(argv):
    if len(argv) < 2:
        print("usage: check_skill.py <skill_folder> [--banned-names <file>]")
        return 2
    folder = Path(argv[1]).expanduser().resolve()
    banned_file = None
    if "--banned-names" in argv:
        index = argv.index("--banned-names")
        if index + 1 >= len(argv):
            print("usage: check_skill.py <skill_folder> [--banned-names <file>]")
            return 2
        banned_file = Path(argv[index + 1]).expanduser()
    elif (folder / "banned-names.txt").is_file():
        banned_file = folder / "banned-names.txt"

    errors = []
    if not folder.is_dir():
        print(f"ERROR folder not found: {folder}")
        return 1
    if banned_file is not None and not banned_file.is_file():
        errors.append(f"banned names file not found: {banned_file}")

    skill_md = folder / "SKILL.md"
    skill_yaml = folder / "skill.yaml"
    if not skill_md.is_file():
        errors.append("SKILL.md missing")
    if not skill_yaml.is_file():
        errors.append("skill.yaml missing")
    if errors:
        for e in errors:
            print(f"ERROR {e}")
        return 1

    try:
        import yaml  # type: ignore
        meta = yaml.safe_load(skill_yaml.read_text(encoding="utf-8")) or {}
    except Exception:
        meta = parse_simple_yaml(skill_yaml.read_text(encoding="utf-8"))

    expected_name = folder.name.replace("-", "_")
    name = str(meta.get("name", ""))
    if name != expected_name:
        errors.append(f"skill.yaml name '{name}' does not match folder '{expected_name}'")
    description = str(meta.get("description", ""))
    if not description:
        errors.append("skill.yaml description is empty")
    elif len(description) > 1024:
        errors.append(f"skill.yaml description is {len(description)} chars, over 1024")
    for field in ("title", "category"):
        if not meta.get(field):
            errors.append(f"skill.yaml {field} is empty")

    body = skill_md.read_text(encoding="utf-8")
    lines = body.splitlines()
    if len(lines) > 500:
        errors.append(f"SKILL.md is {len(lines)} lines, over 500")
    if "## Finding more capabilities" not in body and "## Available connectors" not in body:
        errors.append("SKILL.md has no Finding more capabilities section")

    for ref in sorted(set(re.findall(r"references/([A-Za-z0-9._-]+\.md)", body))):
        if not (folder / "references" / ref).is_file():
            errors.append(f"linked reference missing: references/{ref}")

    text_files = [
        p for p in folder.rglob("*")
        if p.is_file()
        and ".git" not in p.relative_to(folder).parts
        and p.suffix in (".md", ".yaml", ".yml", ".txt", ".py", ".sh", ".json", ".toml")
    ]
    for path in text_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(f"secret shaped value in {path.relative_to(folder)}")
                break

    if banned_file and banned_file.is_file():
        names = [n.strip() for n in banned_file.read_text(encoding="utf-8").splitlines() if n.strip()]
        in_example = False
        for lineno, line in enumerate(lines, 1):
            if line.startswith("## "):
                in_example = "example" in line.lower()
            if in_example:
                continue
            for banned in names:
                if banned and banned in line:
                    errors.append(f"banned instance name '{banned}' in SKILL.md line {lineno}")

    if errors:
        for e in errors:
            print(f"ERROR {e}")
        return 1
    banned_note = "banned names scanned" if banned_file else "banned name scan SKIPPED (no banned-names.txt)"
    print(f"OK {folder.name}: name match, description {len(description)} chars, SKILL.md {len(lines)} lines, references and secrets clean, {banned_note}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
