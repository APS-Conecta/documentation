#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""gen-errores — the known bugs a person can run into, by app, for proyecto/errores-conocidos.

Writes `_generated/errores.md` (never committed), which that page includes, from the issues of the catalogue's public
repositories: each one labelled `bug` whose body fills the two Spanish sections of the org's bug form. Anybody can
write an issue, but only the organization labels it, so the label is what lets it in; its text enters as plain text,
cut at LIMIT characters. One labelled `security-critical` is never shown or counted. A fixed bug names the first
release after its closing and leaves with the suite's next one. The build fails when GitHub does not answer.
"""
from __future__ import annotations

import importlib
import re
import textwrap
import xml.etree.ElementTree as ET
from pathlib import Path

import github
import upstreamlib as u

catalogue = importlib.import_module("gen-catalogo")

SUITE = "gestion-aio"
TRUSTED, SECRET = "bug", "security-critical"
FIELDS = ("Qué pasa", "Qué hacer mientras tanto")
UNANSWERED = "_No response_"  # what GitHub writes for a form's empty field
LIMIT = 400
HEADER = f"| {' | '.join(FIELDS)} | Corregido en |\n|---|---|---|\n"
NONE = "Por ahora no hay errores conocidos.\n"
OPEN, UNRELEASED = "Aún sin corregir", "Corregido; su versión aún no sale"
NAMES = {SUITE: "La suite", u.SITE_REPO: "Este sitio"}  # the repositories without an info.xml that people know


def plain(text: str) -> str:
    """A stranger's words as one line of literal text: no invisible character, every mark escaped."""
    shown = "".join(c for c in text if c.isprintable() or c.isspace())
    # the product's name beside «aplicación móvil», or a «NextCloud», would turn rebrand-check red
    named = u.CASE_VARIANT.sub("la suite", shown)
    return re.sub(r"([!-/:-@\[-`{-~])", r"\\\1", textwrap.shorten(named, LIMIT, placeholder=" …"))


def field(body: str, title: str) -> str:
    """A section of the bug form, up to the next heading; «» when it is absent or empty."""
    found = re.search(rf"^### {title}\s*$(.*?)(?=^#{{1,6}}\s|\Z)", body, re.M | re.S)
    text = found[1].strip() if found else ""
    return "" if text == UNANSWERED else plain(text)


def fixed_in(issue: dict, releases: list[dict], suite: list[dict]) -> str | None:
    """The «Corregido en» cell; None when the bug is out of the table."""
    if issue["state"] == "open":
        return OPEN
    if issue["state_reason"] not in ("completed", None) or not releases:
        return None
    release = next((r for r in releases if r["published_at"] > issue["closed_at"]), None)
    if release is None:
        return UNRELEASED
    return None if suite and suite[-1]["published_at"] > release["published_at"] else release["tag_name"]


def name(row: dict) -> str:
    info = u.clone_dir(row) / "appinfo" / "info.xml"
    return ET.parse(info).findtext("name") if info.is_file() else NAMES.get(row["repo"], row["repo"])


def bugs(repo: str, api) -> list[tuple[dict, list[str]]]:
    """The repository's (issue, both fields) that may appear."""
    found = []
    for issue in github.read(f"repos/{github.ORG}/{repo}/issues?labels={TRUSTED}&state=all&per_page=100", api):
        labels = {label["name"] for label in issue["labels"]}
        cells = [field(issue["body"] or "", title) for title in FIELDS]
        if "pull_request" not in issue and TRUSTED in labels and SECRET not in labels and all(cells):
            found.append((issue, cells))
    return found


def generate(rows: list[dict], out: Path, api=github.gh) -> int:
    private, _ = catalogue.org_visibility(rows, api)
    suite = github.releases(SUITE, api)
    parts, total = [], 0
    for row in rows:
        repo = row["repo"]
        found = bugs(repo, api) if private.get(repo) is False else []
        releases = suite if repo == SUITE else github.releases(repo, api) if found else []
        lines = [f"| {' | '.join([*cells, version])} |\n" for issue, cells in found
                 if (version := fixed_in(issue, releases, suite))]
        if lines:
            parts.append(f"### {name(row)}\n\n{HEADER}{''.join(lines)}")
        total += len(lines)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(parts) or NONE, encoding="utf-8")
    print(f"[gen-errores] {total} bugs")
    return total


if __name__ == "__main__":
    generate(u.catalogue_rows(), u.ROOT / "_generated" / "errores.md")
