#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Fetches each screen-flagged app's capture into capturas/ (APS-Conecta/.github#22, «Screenshots»).

A catalogo.yml row with `screen: true` gets capturas/<slug>.png, the hubs' slug of its repository
(upstreamlib.slug_for): the release asset named after the repository, <repo>.png, from the newest
published release of a SOURCES repository that carries it, test pre-releases included. Only those
slug names are written, so the hand-made captures stay as they are, and `make html` publishes every
file of capturas/ under _images/, the URL a README embeds (check-structure's CAPTURES_URL). A
flagged row that no release carries is reported as AVISO and fails nothing: failing on it is the
README checks' job once README_ENFORCED is on. The token travels in the environment (GH_TOKEN),
never in argv or a URL.
"""
from __future__ import annotations

import importlib
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import upstreamlib as u  # noqa: E402

structure = importlib.import_module("check-structure")

ORG = "APS-Conecta"
# The repositories whose releases carry the shots: gestion-aio's release run attaches the acceptance
# run's shot of each suite app with a screen, and buscador-documental's attaches its own.
SOURCES = ("gestion-aio", "buscador-documental")
CAPTURES = structure.CAPTURES
# A published release as one JSON line: its tag, when it was published and its assets' names.
RELEASES_JQ = ".[] | select(.draft | not) | {tag_name, published_at, assets: [.assets[].name]}"


def gh(args: list[str]) -> str:
    """`gh` with GH_TOKEN from the environment; a failed call stops the fetch, with gh's own error."""
    return subprocess.run(["gh", *args], stdout=subprocess.PIPE, text=True, check=True).stdout


def releases(repo: str) -> list[dict]:
    """The published releases of ORG/repo, every page of them."""
    out = gh(["api", "--paginate", f"repos/{ORG}/{repo}/releases?per_page=100", "--jq", RELEASES_JQ])
    return [json.loads(line) for line in out.splitlines()]


def download(repo: str, tag: str, asset: str, path: Path) -> None:
    """The asset of ORG/repo's release `tag`, written to `path`."""
    gh(["release", "download", tag, "--repo", f"{ORG}/{repo}", "--pattern", asset,
        "--output", str(path), "--clobber"])


def main(argv: list[str]) -> int:
    rows = [row for row in u.catalogue_rows() if u.has_screen(row)]
    newest_first = sorted(((repo, rel) for repo in SOURCES for rel in releases(repo)),
                          key=lambda hit: hit[1]["published_at"], reverse=True)
    missing = 0
    for row in rows:
        asset = f"{row['repo']}.png"
        hit = next(((repo, rel["tag_name"]) for repo, rel in newest_first if asset in rel["assets"]), None)
        if hit is None:
            sources = " ni de ".join(f"{ORG}/{repo}" for repo in SOURCES)
            print(f"AVISO {row['repo']}: falta la captura (ninguna versión de {sources} lleva {asset})")
            missing += 1
            continue
        name = f"{u.slug_for(row['repo'])}.png"
        download(*hit, asset, CAPTURES / name)
        print(f"[fetch-captures] {structure.CAPTURES_DIR}/{name}: {asset} de {ORG}/{hit[0]} {hit[1]}")
    print(f"[fetch-captures] {len(rows)} fila(s) con screen: true; {len(rows) - missing} captura(s),"
          f" {missing} sin versión que la lleve")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
