#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""gen-novedades — each repository's «Novedades», from its own NOVEDADES.md, for proyecto/novedades/<repo>.

Writes `_generated/novedades/<repo>.md` (never committed), which that page includes: the sections of the versions the
repository has released. A released version without a section fails the build with its name, unless its release is newer
than the checkout, which cannot hold the section yet. A section whose release is not out waits: the page leaves it out,
the log names it, and the first build after the release shows it. The suite's releases after the last one its file holds
bring their own notes, which their release workflow writes (APS-Conecta/gestion-aio#335). The build fails when GitHub
does not answer.
"""
from __future__ import annotations

import importlib
import re
from datetime import datetime
from pathlib import Path

import github
import upstreamlib as u

catalogue = importlib.import_module("gen-catalogo")

SUITE = "gestion-aio"
# The paragraph that opens the notes of each suite release: how to install it.
INSTALL = re.compile(r"\AInstala .*install\.sh \| sudo bash\s*")
NOTHING = "Sin cambios visibles."
# Nextcloud's own version, Assistant or original app: the site's rename leaves its name alone (_ext/rebrand.py).
VENDOR = re.compile(r"(\b(?:[Aa]sistente(?: de inteligencia artificial)?|original) de )Nextcloud\b|\bNextcloud(?= \d)")


def owed(rows: list[dict]) -> list[dict]:
    """The catalogue rows that owe a «Novedades» page."""
    return [row for row in rows if row["kind"] in catalogue.NOVEDADES_KINDS]


def read(text: str) -> tuple[str, dict[str, str]]:
    """A NOVEDADES.md as its title and its sections by version, in the file's order."""
    title, *found = re.split(r"^(?=## \S)", re.sub(r"<!--.*?-->\s*", "", text, flags=re.S), flags=re.M)
    return title, {section.split()[1]: section.rstrip() + "\n" for section in found}


def notes(version: str, release: dict) -> str:
    """The section of a suite release, from the notes it was published with."""
    lists = INSTALL.sub("", (release["body"] or "").replace("\r\n", "\n")).strip()
    return f"## {version} - {release['published_at'][:10]}\n\n{lists or NOTHING}\n"


def page(repo: str, text: str, releases: list[dict], cloned: float) -> tuple[str, list[str]]:
    """The page of a repository whose checkout dates from `cloned`, and its released versions without a section."""
    title, sections = read(text)
    released = {release["tag_name"].removeprefix("v"): release for release in releases}
    if repo == SUITE:
        versions = list(released)
        last = max((i for i, version in enumerate(versions) if version in sections), default=-1)
        sections = {v: notes(v, released[v]) for v in reversed(versions[last + 1:])} | sections
    missing = []
    for version in sorted(released.keys() - sections.keys()):
        if datetime.fromisoformat(released[version]["published_at"]).timestamp() <= cloned:
            missing.append(version)
        else:
            print(f"[gen-novedades] {repo} {version}: released after this checkout; the next build shows it")
    for version in sorted(sections.keys() - released.keys()):
        print(f"[gen-novedades] {repo} {version}: its release is not out; the page leaves it out")
    shown = "\n".join(section for version, section in sections.items() if version in released)
    return VENDOR.sub(r"\1{vendor}`Nextcloud`", title + shown), missing


def generate(rows: list[dict], out: Path, api=github.gh) -> None:
    pages, errors = {}, []
    for row in owed(rows):
        repo, clone = row["repo"], u.clone_dir(row)
        file = clone / "NOVEDADES.md"
        text = file.read_text(encoding="utf-8") if file.is_file() else ""
        cloned = (clone / ".git" / "HEAD").stat().st_mtime
        pages[u.slug_for(repo)], missing = page(repo, text, github.releases(repo, api), cloned)
        errors += [f"[gen-novedades] ERROR: {repo} {version}: it is released and NOVEDADES.md has no section "
                   f"«## {version} - AAAA-MM-DD»" for version in missing]
    if errors:
        raise SystemExit("\n".join(errors))
    out.mkdir(parents=True, exist_ok=True)
    for slug, text in pages.items():
        (out / f"{slug}.md").write_text(text, encoding="utf-8")
    print(f"[gen-novedades] {len(pages)} pages")


if __name__ == "__main__":
    generate(u.catalogue_rows(), u.ROOT / "_generated" / "novedades")
