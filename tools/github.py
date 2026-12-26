# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""What the generators read from GitHub, through `gh`: the token travels in the environment, never in argv or a URL."""
from __future__ import annotations

import json
import subprocess

ORG = "APS-Conecta"


def gh(path: str, jq: str) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", "api", "--paginate", path, "--jq", jq], capture_output=True, text=True)


def read(path: str, api=gh) -> list[dict]:
    """Every entry of a list, from all its pages. A refused request stops the build."""
    proc = api(path, ".[]")
    if proc.returncode != 0:
        raise SystemExit(f"[github] ERROR: {path}: {proc.stderr.strip()}")
    # not splitlines(): it also cuts at a U+2028 inside a text
    return [json.loads(line) for line in proc.stdout.split("\n") if line]


def releases(repo: str, api=gh) -> list[dict]:
    """The published releases of a repository, oldest first, without drafts or prereleases."""
    found = read(f"repos/{ORG}/{repo}/releases?per_page=100", api)
    return sorted((r for r in found if not r["draft"] and not r["prerelease"]), key=lambda r: r["published_at"])
