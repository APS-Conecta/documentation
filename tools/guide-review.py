#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""guide-review — the guides whose `version` is behind the app a centre has, for the monthly issue.

A guide is behind when the suite's latest release brings a later version of its app than the one the guide was followed
on: a centre only has what its suite brings, so a newer release of the app is shown but puts no guide behind. A guide
whose `version` cannot be read, or whose app does not answer or is not named in the suite's `aps/pins.json`, is listed
as not checked. A suite release without that file brings each app's newest release. The run stops when the suite does
not answer.

    python3 tools/guide-review.py            prints the list
    python3 tools/guide-review.py --issue    also writes it to the workflow's open issue, or opens one
"""
from __future__ import annotations

import base64
import importlib
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

import github
import upstreamlib as u

structure = importlib.import_module("check-structure")

SUITE = "gestion-aio"
NEXTCLOUD = "Nextcloud Server"  # the name in a `version` that is no app's: the suite ships it
ITEM = re.compile(r"(.+) (\d+(?:\.\d+)+)")
BETWEEN = re.compile(r"(?<=\d)(?:, | [ye] )")
TITLE = "docs: guides behind the released suite"
ISSUES = f"repos/{github.ORG}/{u.SITE_REPO}/issues"


def named(meta: dict) -> list[tuple[str, str, str]]:
    """(repository, name, version) of each app in a page's `version`, which names its `apps` in their order, without the
    suite. Empty when it does not."""
    items = [ITEM.fullmatch(part) for part in BETWEEN.split(str(meta["version"]))]
    apps = [app for app in meta["apps"] if app != SUITE]
    if not all(items) or len(apps) != sum(item[1] != NEXTCLOUD for item in items):
        return []
    return [(SUITE if item[1] == NEXTCLOUD else apps.pop(0), item[1], item[2]) for item in items]


def guides(root: Path) -> list[tuple[str, str, list]]:
    """(page, `version`, named()) of each page that has a `version`."""
    found = []
    for path in sorted(p for folder in structure.SITE_STRUCTURE["dirs"] for p in (root / folder).rglob("*.md")):
        meta = yaml.safe_load(structure.FRONT_MATTER.match(path.read_text(encoding="utf-8"))[1])
        if meta.get("version"):
            found.append((path.relative_to(root).as_posix(), meta["version"], named(meta)))
    return found


def newest(repo: str) -> str | None:
    """The version of the repository's latest release; None when GitHub gives none."""
    try:
        return github.releases(repo)[-1]["tag_name"].removeprefix("v")
    except (SystemExit, IndexError) as refused:
        print(f"[guide-review] {repo}: no release read: {refused}", file=sys.stderr)
        return None


def suite_file(path: str, tag: str) -> str:
    """A file of the suite's release; empty when that release does not have it."""
    answer = github.gh(f"repos/{github.ORG}/{SUITE}/contents/{path}?ref={tag}", ".content")
    if answer.returncode == 0:
        return base64.b64decode(answer.stdout).decode()
    if "HTTP 404" in answer.stderr:
        return ""
    raise SystemExit(f"[guide-review] ERROR: {SUITE} {tag}: {path}: {answer.stderr.strip()}")


def nextcloud(tag: str) -> str | None:
    """The Nextcloud version of the suite's release: its own image's, else the one of the AIO image under it."""
    source = u.config()["source"]["version_from"]
    for path in (source["file"].removeprefix(f"{SUITE}/"), "Containers/nextcloud/Dockerfile"):
        if found := re.search(source["pattern"], suite_file(path, tag)):
            return found[1]
    return None


def order(version: str) -> list[int]:
    return [int(number) for number in re.findall(r"\d+", version)]


def review(root: Path) -> tuple[bool, str]:
    """Whether a guide is behind, and the list."""
    pages = guides(root)
    tag = github.releases(SUITE)[-1]["tag_name"]
    latest = {repo: newest(repo) for repo in {repo for *_, apps in pages for repo, *_ in apps} - {SUITE}}
    latest[SUITE] = nextcloud(tag)
    # a release without the file installs each app's newest; an app that the file does not name is not checked
    listed = suite_file("aps/pins.json", tag)
    pins = {app["repo"]: app["tag"] for app in json.loads(listed) if "tag" in app} if listed else None
    behind, unchecked = "", ""
    for page, version, apps in pages:
        if not apps:
            unchecked += f"- `{page}`: `version: {version}` does not name each of its `apps`\n"
        late = []
        for repo, name, followed in apps:
            if latest[repo] is None:
                unchecked += f"- `{page}`: {name} {followed}, no release of {repo} was read\n"
                continue
            if pins is None or repo == SUITE:  # the file never names the suite itself
                brings = latest[repo]
            elif pin := pins.get(f"{github.ORG}/{repo}"):
                brings = pin.removeprefix("v")
            else:
                unchecked += f"- `{page}`: {name} {followed}, the suite's `aps/pins.json` does not name {repo}\n"
                continue
            if order(followed) < order(brings):
                newer = f" (newest release: {latest[repo]})" if latest[repo] != brings else ""
                late.append(f"{name} {followed}, the suite brings {brings}{newer}")
        if late:
            behind += f"- `{page}`: {'; '.join(late)}\n"
    text = (f"These guides were followed on an older version than the one the suite {tag} brings. Follow each one on"
            f" that version, correct it and write the version in its `version`.\n\n{behind}" if behind
            else f"No checked guide is behind the suite {tag}.\n")
    return bool(behind), text + (f"\nNot checked:\n\n{unchecked}" if unchecked else "")


def main(issue: bool, root: Path = u.ROOT) -> None:
    behind, text = review(root)
    print(text, end="")
    if not issue:
        return
    # the workflow's own issues, whatever their labels are by then: nobody else's issue is overwritten
    mine = github.read(f"{ISSUES}?state=open&creator=github-actions%5Bbot%5D&per_page=100")
    number = next((found["number"] for found in mine if found["title"] == TITLE), None)
    body = f"body={text}\n`.github/workflows/guide-review.yml` rewrites this text on the first day of each month.\n"
    if number:
        write = ["-X", "PATCH", f"{ISSUES}/{number}"]
    elif behind:
        write = [ISSUES, "-f", f"title={TITLE}", "-f", "labels[]=ready-for-agent"]
    else:
        return
    subprocess.run(["gh", "api", *write, "-f", body], check=True, stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    main("--issue" in sys.argv[1:])
