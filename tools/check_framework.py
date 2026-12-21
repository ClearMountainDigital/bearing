#!/usr/bin/env python3
"""Check Bearing's Markdown conventions offline. Run with Python 3.9 or newer.

This checks documentation structure and local references, not the validity of
external sources or the substance of an assessment. It deliberately understands
a small Markdown subset: hash headings, pipe tables, single-line links, link
definitions and HTML href/src/id attributes. Fenced examples are ignored.
"""

import argparse
import html
import os
import posixpath
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

POLICY = "policy/AI-Use-Policy.md"
FORMS = "policy/Implementation-Records.md"
CHECKLIST = "appendices/appendix_b_assessment_checklist.md"
POLICY_SECTIONS = [
    "1 Scope and decisions", "2 Authorization and data handling",
    "3 Evidence and judgment", "4 Review and release",
    "5 Records and corrections", "6 Oversight and adoption",
]
RECORDS = [
    "Adoption record", "Approved use record", "Evaluation record",
    "Product review record", "Correction record",
]
CONTROL_SECTIONS = [
    "Rule", "Why it matters", "How to apply it", "What to keep",
    "How to check it", "Worked example", "Related guidance",
]
HISTORY = {"LICENSE.md", "CHANGELOG.md"}
STALE = re.compile(
    r"\b(?:CTI-AIU|AIU)\b|github\.com/centerforcyberintelligence/|"
    r"hits\.sh/|img\.shields\.io/|\[(?:ORGANIZATION NAME|APPROVED MODEL \d+|"
    r"SECURITY TEAM|TIMEFRAME|RETENTION PERIOD|GOVERNANCE TEAM)\]", re.I,
)
UNFINISHED = re.compile(r"\b(?:TODO|FIXME|TBD)\b|^\s*(?:<{7,}|>{7,}|\|{7,})(?:\s|$)")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)(?:\s+#+)?\s*$")
STEP = re.compile(r"^\*\*(\d+\.\d+)\*\*\s+(.+)")
# Match the destination, including optional angle brackets or balanced parentheses.
LINK = re.compile(
    r"(?:\]\(\s*|^ {0,3}\[[^\]]+\]:\s*)"
    r"(<[^>]+>|(?:\\.|[^\s()\\]|\([^()]*\))+)"
)
ATTRIBUTE = re.compile(r"""\b(href|src|id|name)\s*=\s*["']([^"']+)["']""", re.I)


@dataclass
class Document:
    headings: list[tuple[int, str]]
    anchors: set[str]
    rows: list[tuple[int, str, list[str]]]
    body: list[tuple[int, str, str]]


def prose(lines):
    """Keep line numbers stable when removing fenced code and HTML comments."""
    fence = None
    comment = False
    for number, line in enumerate(lines, 1):
        if not line.startswith(">>>>>>>"):
            line = re.sub(r"^(?: {0,3}> ?)+", "", line)
        if fence:
            if fence.fullmatch(line):
                fence = None
            continue
        start = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if start:
            marker = start[1]
            fence = re.compile(r" {0,3}" + marker[0] + "{%d,}" % len(marker) + r"\s*")
            continue
        original = line
        if comment:
            _, end, line = line.partition("-->")
            comment = not end
        line = re.sub(r"<!--.*?-->", "", line)
        if "<!--" in line:
            line, comment = line.split("<!--", 1)[0], True
        yield number, line, original


def slug(title):
    """Approximate GitHub's heading IDs for the formatting used in this repo."""
    title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", title)
    title = html.unescape(re.sub(r"<[^>]*>", "", title)).lower()
    return re.sub(r"[^\w -]", "", title).replace(" ", "-")


def cells(line):
    """Split a table row without counting escaped vertical bars as separators."""
    line = line.strip()
    if "|" not in line:
        return []
    parts = re.split(r"(?<!\\)\|", line)
    if parts[0] == "":
        parts.pop(0)
    if parts and parts[-1] == "":
        parts.pop()
    return [c.strip() for c in parts]


class Framework:
    def __init__(self, root):
        self.root = root
        self.errors = []
        self.paths = set()
        self.docs = {}
        self.links = []
        self.count = Counter()

    def error(self, path, number, reason):
        self.errors.append(f"{path}:{number}: {reason}")

    def read(self):
        # Compare stored names, not Path.exists(), even on case-insensitive disks.
        for base, dirs, files in os.walk(self.root):
            folder = Path(base)
            dirs[:] = [d for d in dirs if d != ".git" and not (folder / d).is_symlink()]
            self.paths.add(folder.relative_to(self.root).as_posix())
            for filename in files:
                path = folder / filename
                if filename == ".git" or path.is_symlink():
                    continue
                self.paths.add(path.relative_to(self.root).as_posix())
        for path in sorted(self.paths):
            if path.lower().endswith(".md"):
                try:
                    lines = (self.root / path).read_text(encoding="utf-8-sig").splitlines()
                except (OSError, UnicodeError) as exc:
                    self.error(path, 1, str(exc))
                    continue
                self.docs[path] = self.scan(path, lines)

    def scan(self, path, lines):
        headings, anchors, rows, body = [], set(), [], []
        width, previous, section = 0, [], ""
        stale = False
        for n, raw, original in prose(lines):
            line = re.sub(r"(`+).*?\1", "code", raw)
            if UNFINISHED.search(line) or (raw != original and UNFINISHED.search(original)):
                self.error(path, n, "unfinished note or merge marker")
            if path not in HISTORY and not stale:
                match = STALE.search(line)
                if match:
                    self.error(path, n, f"outdated reference {match[0]!r} in active guidance")
                    stale = True

            for link in LINK.findall(line):
                self.links.append((path, n, re.sub(r"\\(.)", r"\1", link.strip("<>"))))
            for tag in re.findall(r"<[a-zA-Z][^>]*>", line):
                for attr, value in ATTRIBUTE.findall(tag):
                    if attr.lower() in ("id", "name"):
                        anchors.add(value)
                    else:
                        self.links.append((path, n, value))

            heading = HEADING.match(raw)
            if heading:
                name = heading[2]
                base = key = slug(name)
                suffix = 0
                while key in anchors:
                    suffix += 1
                    key = f"{base}-{suffix}"
                anchors.add(key)
                if len(heading[1]) == 2:
                    section = name
                    headings.append((n, name))
            elif line.strip() not in ("", "---"):
                body.append((n, section, line))

            row = cells(line)
            if row and all(re.fullmatch(r":?-+:?", c) for c in row):
                width = len(row)
                self.count["tables"] += 1
                if len(previous) != width:
                    self.error(path, n, f"table header has {len(previous)} cells, divider has {width}")
            elif width and row:
                if len(row) != width:
                    self.error(path, n, f"table row has {len(row)} cells, expected {width}")
                rows.append((n, section, row))
            else:
                width = 0
            previous = row
        return Document(headings, anchors, rows, body)

    def check_links(self):
        for path, n, link in self.links:
            if re.match(r"^(?:[a-zA-Z][\w+.-]*:|//)", link):
                continue
            self.count["links"] += 1
            dest, _, anchor = html.unescape(link).partition("#")
            dest = unquote(dest.partition("?")[0])
            target = path
            if dest:
                base = "" if dest.startswith("/") else posixpath.dirname(path)
                target = posixpath.normpath(posixpath.join(base, dest.lstrip("/")))
            if target not in self.paths:
                actual = next((p for p in self.paths if p.casefold() == target.casefold()), None)
                hint = f"use exact case {actual!r}" if actual else "target missing"
                self.error(path, n, f"{hint} for {link!r}")
                continue
            if anchor:
                self.count["anchors"] += 1
                if target not in self.docs:
                    target = posixpath.normpath(posixpath.join(target, "README.md"))
                if target not in self.docs or unquote(anchor) not in self.docs[target].anchors:
                    self.error(path, n, f"missing section or anchor in {link!r}")

    def check_sections(self, path, required):
        if path not in self.docs:
            self.error(path, 1, "required document missing")
            return []
        doc = self.docs[path]
        found = [h for _, h in doc.headings if path != POLICY or re.match(r"^\d", h)]
        if found != required:
            self.error(path, 1, "expected these sections in order: " + ", ".join(required))
        filled = {section for _, section, _ in doc.body}
        for n, section in doc.headings:
            if section in required and section not in filled:
                self.error(path, n, f"empty section {section!r}")
            if path == FORMS and not any(name == section for _, name, _ in doc.rows):
                self.error(path, n, f"missing record table in {section!r}")
        return doc.body

    def check_structure(self):
        self.check_sections(POLICY, POLICY_SECTIONS)
        self.check_sections(FORMS, RECORDS)
        expected = []
        for control in range(1, 8):
            path = f"CTI-AI-{control}.md"
            body = self.check_sections(path, CONTROL_SECTIONS)
            index = 0
            for n, section, line in body:
                match = STEP.match(line)
                if not match:
                    continue
                index += 1
                step = f"{control}.{index}"
                if section != "How to apply it" or match[1] != step:
                    self.error(path, n, f"expected step {step} under 'How to apply it'")
                expected.append(match[1])
            if not index:
                self.error(path, 1, "no numbered steps found")
        self.count["steps"] = len(expected)
        if CHECKLIST not in self.docs:
            self.error(CHECKLIST, 1, "assessment checklist missing")
            return
        actual = []
        for n, _, row in self.docs[CHECKLIST].rows:
            if re.fullmatch(r"\d+\.\d+", row[0]):
                actual.append(row[0])
                if len(row) != 4 or not all(row):
                    self.error(CHECKLIST, n, f"step {row[0]} needs a check, proof and response")
        self.count["checks"] = len(actual)
        if actual != expected:
            missing = list((Counter(expected) - Counter(actual)).elements())
            extra = list((Counter(actual) - Counter(expected)).elements())
            detail = f"missing {missing}, extra {extra}" if missing or extra else "steps out of order"
            self.error(CHECKLIST, 1, f"checklist must match control steps ({detail})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path(__file__).resolve().parents[1],
                        help="repository root (defaults to the directory above tools)")
    root = parser.parse_args().root.resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")
    check = Framework(root)
    check.read()
    check.check_links()
    check.check_structure()
    for problem in check.errors:
        print(problem, file=sys.stderr)
    c = check.count
    print(f"Checked {len(check.docs)} Markdown files, {c['links']} local links and assets "
          f"({c['anchors']} with anchors), {c['tables']} tables, "
          f"{c['steps']} control steps and {c['checks']} checklist entries.")
    if check.errors:
        print(f"FAIL — {len(check.errors)} issue(s). See the file and line numbers above.")
        return 1
    print("PASS — policy, forms, controls, checklist and local documentation checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
