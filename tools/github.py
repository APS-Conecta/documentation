# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""What the build reads from GitHub. The token travels in the environment, never in argv or a URL."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ORG = "APS-Conecta"
WAITS = (5, 10, 20, 30)  # seconds before each new try: a refusal of one minute passes
# Seconds of refused tries and waits, counted together, past which one CI job starts no new try. A single try of git or gh
# has no limit of its own.
JOB_WAIT = 120
# The other side sent a 5xx or a 429, or refused or cut the connection. Any other failure is final.
REFUSED = re.compile(r"(HTTP|error:) (429|5\d\d)|could not resolve host|error connecting to|failed to connect|timed? ?out"
                     r"|connection (refused|reset|closed)|(: |unexpected )eof|curl:? \(?(16|18|35|52|55|56|92)\b"
                     r"|empty reply|stream error|not closed cleanly|goaway|ssl_error_syscall"
                     r"|non-properly terminated|tls packet|gnutls recv error|broken pipe", re.I)


def run(*command: str) -> subprocess.CompletedProcess:
    """A git, gh or curl command. It runs again after each of WAITS while its stderr is REFUSED. The refused tries and the
    waits of one CI job count together, up to JOB_WAIT; a single try of git or gh has no limit of its own."""
    job = Path(os.environ["RUNNER_TEMP"], "waited") if "RUNNER_TEMP" in os.environ else Path(os.devnull)
    for wait in (*WAITS, JOB_WAIT + 1):  # the last one is never waited
        start = time.monotonic()
        done = subprocess.run(command, capture_output=True, text=True)
        if done.returncode == 0 or not REFUSED.search(done.stderr):
            return done
        spent = time.monotonic() - start + float(job.exists() and job.read_text() or 0)
        job.write_text(str(spent + wait if spent + wait <= JOB_WAIT else spent))
        if spent + wait > JOB_WAIT:
            return done
        print(f"[github] refused, next try in {wait} s: {done.stderr.strip()}", file=sys.stderr)
        time.sleep(wait)


def gh(path: str, jq: str) -> subprocess.CompletedProcess:
    return run("gh", "api", "--paginate", path, "--jq", jq)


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


if __name__ == "__main__":  # tools/again.sh
    done = run(*sys.argv[1:])
    print(done.stdout, end="")
    print(done.stderr, end="", file=sys.stderr)
    sys.exit(done.returncode and f"[github] ERROR: {' '.join(sys.argv[1:])}")
