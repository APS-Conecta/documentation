#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""gen-contribuir — the «Contribuir» page: the org's CONTRIBUTING.md, read from the build's clone of the `.github` row.

The page is a link to the clone's file, so the site shows the text GitHub serves and keeps no copy of it. A clone
without the file fails the build.
"""
from __future__ import annotations

import sys
from pathlib import Path

import upstreamlib as u

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_generated" / "contribuir.md"


def link(org_root: Path, out: Path) -> None:
    source = org_root / ".github" / "CONTRIBUTING.md"
    if not source.is_file():
        print(f"[gen-contribuir] ERROR: no {source} — clone the .github row with tools/roster.sh", file=sys.stderr)
        raise SystemExit(1)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.unlink(missing_ok=True)
    out.symlink_to(source.resolve())


def main() -> int:
    link(u.org_root(), OUT)
    print(f"[gen-contribuir] {OUT.relative_to(ROOT)} → {OUT.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
