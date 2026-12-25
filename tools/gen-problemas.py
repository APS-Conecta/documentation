#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""gen-problemas — the «Problemas frecuentes» rows of every guide, by symptom, for proyecto/resolver-un-problema.

Writes `_generated/problemas.md` (never committed), which that page includes: one table per reader, each row with a
link to its guide. A page without the section is absent; one whose section holds another shape fails the build with
its name. An `{upstream}` block is a code fence here, so Nextcloud's own text is never read.
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
SECTION = "Problemas frecuentes"
READERS = {
    "usuario": "Si usas la suite",
    "administracion": "Si la administras",
    "desarrollo": "Si la desarrollas",
}
ACTION, MEANING = "Qué hacer", "Qué significa"
RELATIVE_LINK = re.compile(r"\]\((?![#/]|https?:)|\{doc\}`(?:[^`<]*<)?(?![^`]*<|/)")


def read(text: str) -> tuple[list[tuple[str, str]], str]:
    """The section's (symptom, what to do) rows, and what is wrong with it."""
    rows, cells, header, inside, found = [], [], False, False, False
    tokens = MarkdownIt("commonmark").enable("table").parse(text)
    for token, following in zip(tokens, tokens[1:]):
        if token.type == "heading_open" and token.tag == "h2":
            inside = following.content.lower() == SECTION.lower()
            found |= inside
        elif not inside:
            continue
        elif token.type == "tr_open":
            cells = []
        elif token.type in ("th_open", "td_open"):
            cells.append(following.content.replace("|", r"\|"))
            header = token.type == "th_open"
        elif token.type == "tr_close" and header:
            if len(cells) not in (2, 3) or cells[-1] != ACTION or cells[1:-1] not in ([], [MEANING]):
                return [], f"the table's columns are not a symptom, «{MEANING}» (optional) and «{ACTION}»"
        elif token.type == "tr_close":
            if not all(cells):
                return [], f"a row has an empty cell: {cells}"
            if RELATIVE_LINK.search(" ".join(cells)):
                return [], f"a row has a relative link, which leads elsewhere from the index: {cells}"
            rows.append((cells[0], " ".join([*(c.rstrip(".") + "." for c in cells[1:-1]), cells[-1]])))
    return rows, "" if rows or not found else "no table with a row"


def order(symptom: str) -> str:
    """The symptom's letters and digits, without role names, marks or accents."""
    plain = unicodedata.normalize("NFKD", re.sub(r"\{\w+\}", "", symptom)).lower()
    return re.sub(r"[^a-z0-9 ]", "", plain).strip()


def generate(root: Path, out: Path) -> int:
    parts, errors, total = [], [], 0
    for folder, title in READERS.items():
        entries = []
        for path in sorted((root / folder).rglob("*.md")):
            page = path.relative_to(root).as_posix()
            rows, problem = read(path.read_text(encoding="utf-8"))
            if problem:
                errors.append(f"{page}: «{SECTION}»: {problem}")
            entries += [(order(s), f"| {s} | {a} | {{doc}}`/{page.removesuffix('.md')}` |\n") for s, a in rows]
        if entries:
            table = "".join(line for _, line in sorted(entries))
            parts.append(f"### {title}\n\n| Lo que ves | {ACTION} | Guía |\n|---|---|---|\n{table}")
        total += len(entries)
    if errors:
        print("\n".join(f"[gen-problemas] ERROR: {e}" for e in errors), file=sys.stderr)
        raise SystemExit(1)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(parts), encoding="utf-8")
    return total


if __name__ == "__main__":
    print(f"[gen-problemas] {generate(ROOT, ROOT / '_generated' / 'problemas.md')} filas")
