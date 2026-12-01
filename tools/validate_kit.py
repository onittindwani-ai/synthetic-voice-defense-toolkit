#!/usr/bin/env python3
"""Check that this kit still has what the README promises.

It counts the parts, checks every check and script has its required sections, and scans every text file
for dash characters, private paths, email addresses, personal storage links and leftover placeholders.
It only reads files. No network. Python 3.9 or newer, standard library only.

Usage:
  python3 tools/validate_kit.py            (prints OK or the list of problems)
  python3 tools/validate_kit.py --counts   (prints the counts only)

Exit codes: 0 all good, 1 problems found.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List

KIT_ROOT = Path(__file__).resolve().parent.parent

EXPECTED_CHECKS = 12
EXPECTED_SCRIPTS = 8
EXPECTED_RECALL_PLANS = 1

CHECK_SECTIONS = ["## What to do", "## You passed when", "## If it fails", "## Source and last verified"]
SCRIPT_SECTIONS = ["## When to use", "## Word for word", "## If it goes wrong", "## Write down"]

# Characters built from code points so this file itself holds no dash character.
DASH_CHARS = [chr(0x2014), chr(0x2013), chr(0x2012), chr(0x2015), chr(0x2212)]

TEXT_SUFFIXES = {".md", ".py", ".json", ".csv", ".yml", ".yaml", ".txt", ""}
SKIP_DIRS = {".git", "__pycache__"}
SKIP_FILES = {"LICENSE"}

PRIVATE_PATTERNS = [
    ("local path", re.compile(r"/Users/")),
    ("personal storage link", re.compile(r"drive\.google\.com|docs\.google\.com|notion\.so", re.I)),
    ("email address", re.compile(r"[A-Za-z0-9._%+]+" + chr(64) + r"[A-Za-z0-9.]+\.[A-Za-z]{2,}")),
    ("placeholder", re.compile(r"\bTODO\b|lorem ipsum|\bFIXME\b", re.I)),
]


def numbered_files(folder: Path) -> List[Path]:
    """Files named NN-something.md directly inside the folder."""
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.iterdir() if p.is_file() and re.match(r"^\d\d-.+\.md$", p.name))


def all_files(folder: Path) -> List[Path]:
    # Names that start with a dot (such as .DS_Store, which Finder adds) are not kit files.
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.iterdir() if p.is_file() and not p.name.startswith("."))


def count_parts(root: Path = KIT_ROOT) -> Dict[str, int]:
    return {
        "wire_checks": len(all_files(root / "checks")),
        "verification_scripts": len(all_files(root / "verification-scripts")),
        "recall_plans": len(all_files(root / "recall-plan")),
    }


def check_numbering(folder: Path, expected: int, label: str) -> List[str]:
    problems: List[str] = []
    files = all_files(folder)
    if len(files) != expected:
        problems.append("%s: expected %d files, found %d" % (label, expected, len(files)))
    names = [p.name for p in numbered_files(folder)]
    want = ["%02d-" % n for n in range(1, expected + 1)]
    for index, prefix in enumerate(want):
        if index >= len(names) or not names[index].startswith(prefix):
            problems.append("%s: missing or misnumbered file %s" % (label, prefix))
    for p in files:
        if p not in numbered_files(folder):
            problems.append("%s: unexpected file %s" % (label, p.name))
    return problems


def check_sections(folder: Path, sections: List[str], label: str, need_date: bool) -> List[str]:
    problems: List[str] = []
    for p in numbered_files(folder):
        text = p.read_text(encoding="utf-8")
        for heading in sections:
            if heading not in text:
                problems.append("%s/%s: missing section '%s'" % (label, p.name, heading))
        if need_date:
            if not re.search(r"^Last verified: \d{4}-\d{2}-\d{2}", text, re.M):
                problems.append("%s/%s: missing 'Last verified: YYYY-MM-DD' line" % (label, p.name))
            if "https://" not in text and "UNVERIFIED" not in text and "Indictment" not in text:
                problems.append("%s/%s: no source link" % (label, p.name))
    return problems


def scan_text(root: Path) -> List[str]:
    problems: List[str] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts) or path.name in SKIP_FILES:
            continue
        if path.suffix not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(root)
        for ch in DASH_CHARS:
            if ch in text:
                problems.append("%s: contains a long dash character (U+%04X)" % (rel, ord(ch)))
        for label, pattern in PRIVATE_PATTERNS:
            if path.name == "validate_kit.py":
                continue
            match = pattern.search(text)
            if match:
                problems.append("%s: %s found: %r" % (rel, label, match.group(0)[:40]))
    return problems


def validate(root: Path = KIT_ROOT) -> List[str]:
    problems: List[str] = []
    problems += check_numbering(root / "checks", EXPECTED_CHECKS, "checks")
    problems += check_numbering(root / "verification-scripts", EXPECTED_SCRIPTS, "verification-scripts")
    plans = all_files(root / "recall-plan")
    if len(plans) != EXPECTED_RECALL_PLANS:
        problems.append("recall-plan: expected %d file, found %d" % (EXPECTED_RECALL_PLANS, len(plans)))
    problems += check_sections(root / "checks", CHECK_SECTIONS, "checks", need_date=True)
    problems += check_sections(root / "verification-scripts", SCRIPT_SECTIONS, "verification-scripts", need_date=False)
    problems += scan_text(root)
    return problems


def main(argv: List[str] = None) -> int:
    parser = argparse.ArgumentParser(description="Validate the Synthetic Voice Defense Toolkit. Read only, offline.")
    parser.add_argument("--counts", action="store_true", help="print the counts of the promised parts only")
    args = parser.parse_args(argv)
    if args.counts:
        for name, value in count_parts().items():
            print("%s: %d" % (name, value))
        return 0
    problems = validate()
    if problems:
        print("PROBLEMS:")
        for line in problems:
            print("  - " + line)
        return 1
    counts = count_parts()
    print("OK: %d wire checks, %d verification scripts, %d recall plan" % (
        counts["wire_checks"], counts["verification_scripts"], counts["recall_plans"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
