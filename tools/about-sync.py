#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Syncs each catalogo.yml row into its repository's GitHub About box.

Three fields per row: description = the row's `role`; homepage = the row's developer page on
the site; topics = TOPICS, plus NEXTCLOUD_TOPICS for a `nextcloud-app` or `app-in-design` row.
Per row: read the repository, skip it when archived, report each drifting field; then (not with
`--dry-run`) write the drifting fields, read them back and exit 1 when any still drifts. Only
catalogue rows are read, and gen-catalogo's load_rows refuses a row that is on `out_of_scope`.
The token travels in the environment (`GH_TOKEN`), never in argv or a URL.
"""
from __future__ import annotations

import importlib
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
catalogue = importlib.import_module("gen-catalogo")

ORG = catalogue.ORG
SITE = "https://aps-conecta.github.io/documentation/"
TOPICS = ("aps-conecta", "atencion-primaria", "salud", "chile")
NEXTCLOUD_TOPICS = ("nextcloud", "nextcloud-app")
# The kinds whose repository is a Nextcloud app, published or not.
NEXTCLOUD_KINDS = ("nextcloud-app", "app-in-design")


def fail(msg: str) -> None:
    print(f"[about-sync] ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def gh(args: list[str]) -> str:
    # GH_TOKEN travels in the environment (the workflow mints it); never in argv or a URL.
    proc = subprocess.run(["gh", *args], capture_output=True, text=True)
    if proc.returncode != 0:
        fail(f"gh {' '.join(args[:3])}…: {proc.stderr.strip()}")
    return proc.stdout


def wanted(row: dict) -> dict:
    """The About box the row asks for."""
    topics = TOPICS + (NEXTCLOUD_TOPICS if row["kind"] in NEXTCLOUD_KINDS else ())
    page = catalogue.developer_page(row).removesuffix(".md")
    return {"description": row["role"], "homepage": f"{SITE}{page}.html", "topics": sorted(topics)}


def read(repo: str, api) -> tuple[dict, bool]:
    """The repository's About box as GitHub shows it, and whether it is archived."""
    data = json.loads(api(["api", f"repos/{ORG}/{repo}"]))
    about = {
        "description": data.get("description") or "",
        "homepage": data.get("homepage") or "",
        "topics": sorted(data.get("topics") or []),
    }
    return about, bool(data.get("archived"))


def drift(want: dict, have: dict) -> list[str]:
    return [field for field in want if want[field] != have[field]]


def write(repo: str, want: dict, fields: list[str], api) -> None:
    edits = [arg for field in ("description", "homepage") if field in fields
             for arg in ("-f", f"{field}={want[field]}")]
    if edits:
        api(["api", "-X", "PATCH", f"repos/{ORG}/{repo}", *edits])
    if "topics" in fields:
        names = [arg for topic in want["topics"] for arg in ("-f", f"names[]={topic}")]
        api(["api", "-X", "PUT", f"repos/{ORG}/{repo}/topics", *names])


def sync(rows: list[dict], dry: bool, api=gh) -> int:
    """Report and (unless dry) write each row's drifting fields; returns the repos that drifted."""
    drifted = 0
    for row in rows:
        repo, want = row["repo"], wanted(row)
        have, archived = read(repo, api)
        if archived:
            print(f"[about-sync] {repo}: archived, skipped")
            continue
        fields = drift(want, have)
        if not fields:
            print(f"[about-sync] {repo}: in sync")
            continue
        drifted += 1
        for field in fields:
            print(f"[about-sync] {repo}: {field} drifts: {have[field]!r} → {want[field]!r}")
        if dry:
            continue
        write(repo, want, fields, api)
        still = drift(want, read(repo, api)[0])
        if still:
            fail(f"{repo}: {', '.join(still)} still drift after the write")
        print(f"[about-sync] {repo}: {', '.join(fields)} written")
    suffix = " (dry-run)" if dry else ""
    print(f"[about-sync] {len(rows)} repositories, {drifted} with drift{suffix}")
    return drifted


def main() -> int:
    sync(catalogue.load_rows(), "--dry-run" in sys.argv[1:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
