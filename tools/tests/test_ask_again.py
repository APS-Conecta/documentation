# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""A refused request of the build (a 5xx, a 429, a refused or cut connection) is asked again; any other answer is final.

Nothing here waits or leaves the machine: `sleep` is replaced, and `git` and `gh` are stand-ins or talk to a local host.
"""

import contextlib
import io
import os
import re
import socket
import subprocess
import sys
import tempfile
import unittest
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import SUITE_ORG, TOOLS, fixture_org, u  # noqa: E402
import github  # noqa: E402

ROOT = TOOLS.parent
REFUSALS = ("gh: Backend.max_conn reached (HTTP 503)",
            "gh: HTTP 429",
            "HTTP 502: Bad Gateway (https://api.github.com/graphql)",
            "error connecting to api.github.com",
            'Get "https://api.github.com/orgs": dial tcp 140.82.112.6:443: connect: connection refused',
            'Get "https://api.github.com/orgs": read tcp 10.0.0.2:4-140.82.112.6:443: read: connection reset by peer',
            'Get "https://api.github.com/orgs": net/http: TLS handshake timeout',
            'Get "https://api.github.com/orgs": EOF',
            "unexpected EOF",
            "stream error: stream ID 1; INTERNAL_ERROR; received from peer",
            "error: RPC failed; curl 56 GnuTLS recv error (-9)\nfatal: early EOF",
            "fatal: unable to access 'https://github.com/x/y/': Could not resolve host: github.com",
            "fatal: unable to access 'https://github.com/x/y/': HTTP/2 stream 1 was not closed cleanly")
FINAL = ("gh: Not Found (HTTP 404)",
         "gh: Bad credentials (HTTP 401)",
         "gh: Resource not accessible by integration (HTTP 403)",
         "GraphQL: Could not resolve to a Repository with the name 'APS-Conecta/x'. (repository)",
         "To get started with GitHub CLI, please run:  gh auth login",
         "fatal: couldn't find remote ref stable99",
         "error: RPC failed; HTTP 403 curl 22 The requested URL returned error: 403\nfatal: early EOF")

# `git` or `gh` that refuses each different request once, and then answers it. The app at …/calendar has the branch
# stable34, the other apps have not.
REFUSE_ONCE = r"""#!/bin/bash
case " $* " in
  *" clone "* | *" fetch "* | *" ls-remote "* | *" checkout "*)
    if ! grep -qxF -- "$*" "$ASKED" 2>/dev/null; then
      echo "$*" >> "$ASKED"
      echo "fatal: unable to access 'https://github.com/': The requested URL returned error: 503" >&2
      exit 128
    fi
    echo "$*" >> "$ASKED" ;;
esac
case "$*" in
  *ls-remote*/calendar.git*) printf 'ref: refs/heads/main\tHEAD\n1\tHEAD\n2\trefs/heads/stable34\n' ;;
  *ls-remote*) printf 'ref: refs/heads/main\tHEAD\n1\tHEAD\n' ;;
esac
"""


@contextlib.contextmanager
def sandbox(**programs):
    """A temporary folder with `programs` (name → script) first on the PATH and outside any CI job's count of waits.
    In a script that starts Python, `time.sleep` writes its seconds to the file `waits` instead."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for name, script in programs.items():
            (tmp / name).write_text(script, encoding="utf-8")
            (tmp / name).chmod(0o755)
        (tmp / "sitecustomize.py").write_text(
            f"import time\ntime.sleep = lambda s: print(s, file=open({str(tmp / 'waits')!r}, 'a'))\n", encoding="utf-8")
        env = {k: v for k, v in os.environ.items() if k not in ("RUNNER_TEMP", "SUITE_SRC", "GH_TOKEN")}
        env |= {"PATH": f"{tmp}:{env['PATH']}", "PYTHONPATH": str(tmp), "ASKED": str(tmp / "asked"),
                "GIT_TERMINAL_PROMPT": "0", "LC_ALL": "C.UTF-8"}
        with mock.patch.dict(os.environ, env, clear=True):
            yield tmp


def lines(path):
    return path.read_text(encoding="utf-8").splitlines() if path.exists() else []


def sh(script, *args):
    return subprocess.run(["bash", "-c", script, "bash", *args], cwd=ROOT, capture_output=True, text=True)


class GitHubReadTest(unittest.TestCase):
    """github.gh, the one function the catalogue and the known bugs ask GitHub with."""

    def ask(self, *said, ask=lambda: github.gh("orgs/APS-Conecta/repos", ".[]"), **env):
        """ask() with a `gh` that fails with each text of `said` in turn, the last one from then on when it is not
        None, and answers `totem` at a None: (what ask returns or the message of its stop, tries, waits)."""
        waits, log = [], io.StringIO()
        with sandbox(gh="") as tmp:
            for i, text in enumerate(said):
                (tmp / f"said{i}").write_text(text or "", encoding="utf-8")
            (tmp / "gh").write_text(f"""#!/bin/bash
echo "$*" >> "$ASKED"
i=$(($(wc -l < "$ASKED") - 1)); [ "$i" -lt {len(said)} ] || i={len(said) - 1}
[ -s "{tmp}/said$i" ] || {{ echo '{{"name": "totem"}}'; exit 0; }}
echo half; cat "{tmp}/said$i" >&2; exit 1
""", encoding="utf-8")
            with (mock.patch.dict(os.environ, {k: v.format(tmp=tmp) for k, v in env.items()}),
                  mock.patch("time.sleep", waits.append), contextlib.redirect_stderr(log)):
                try:
                    answer = ask()
                except SystemExit as stop:
                    answer = str(stop)
            return answer, len(lines(tmp / "asked")), waits

    def test_a_refused_request_is_asked_again_and_the_first_answer_counts(self):
        for refusal in REFUSALS:
            with self.subTest(refusal):
                answer, tries, waits = self.ask(refusal, refusal, None)
                self.assertEqual((answer.returncode, answer.stdout), (0, '{"name": "totem"}\n'))
                self.assertEqual((tries, len(waits)), (3, 2))

    def test_any_other_failure_is_final_at_once(self):
        for final in FINAL:
            with self.subTest(final):
                answer, tries, waits = self.ask(final, None)
                self.assertEqual((answer.returncode, answer.stderr), (1, final))
                self.assertEqual((tries, waits), (1, []))

    def test_a_github_that_goes_on_refusing_stops_the_build_with_the_address(self):
        message, tries, waits = self.ask(REFUSALS[0], ask=lambda: github.read("repos/APS-Conecta/totem/issues"))
        self.assertIn("repos/APS-Conecta/totem/issues: gh: Backend.max_conn reached (HTTP 503)", message)
        self.assertEqual((tries, sum(waits)), (5, 65))

    def test_the_waits_of_one_ci_job_stop_at_two_minutes(self):
        def three_requests():
            return [github.gh(path, ".[]").returncode for path in ("a", "b", "c")]
        codes, tries, waits = self.ask(REFUSALS[0], ask=three_requests, RUNNER_TEMP="{tmp}")
        self.assertEqual(codes, [1, 1, 1])
        self.assertEqual(waits, [5, 10, 20, 30, 5, 10, 20, 5, 10])  # 115 seconds: a longer next wait would pass 120
        self.assertEqual(tries, len(waits) + 3)

    def test_a_blob_that_the_partial_clone_fetches_on_demand_is_asked_again(self):
        with sandbox(git=REFUSE_ONCE.replace('*" checkout "*', '*" show "*')), mock.patch("time.sleep") as sleep:
            with contextlib.redirect_stderr(io.StringIO()):
                u.git(Path("/clone"), "show", "abc:user_manual/index.rst")
        self.assertEqual(sleep.call_count, 1)


class ShellTest(unittest.TestCase):
    """`again` of tools/again.sh, and the scripts that clone and fetch with it."""

    def clone(self, *answers, path="repo.git"):
        """`again git clone` from a local host that gives `answers` in turn, and then serves the repository: a status, or
        "cut" (the connection closes with no answer). Returns (the process, whether it cloned, requests, waits)."""
        asked = []

        class Host(SimpleHTTPRequestHandler):
            def do_GET(self):
                asked.append(self.path)
                if len(asked) > len(answers):
                    super().do_GET()
                elif answers[len(asked) - 1] != "cut":
                    self.send_error(answers[len(asked) - 1])

            def log_message(self, *args):
                pass

        with sandbox() as tmp:
            subprocess.run("git init -q --bare repo.git && t=$(git -C repo.git mktree < /dev/null) && git -C repo.git "
                           "-c user.name=x -c user.email=x@example.org commit-tree -m x $t > c && git -C repo.git "
                           "update-ref HEAD $(cat c) && git -C repo.git update-server-info",
                           shell=True, cwd=tmp, check=True)
            with ThreadingHTTPServer(("127.0.0.1", 0), lambda *a: Host(*a, directory=str(tmp))) as server:
                Thread(target=server.serve_forever, daemon=True).start()
                self.url = f"http://127.0.0.1:{server.server_port}/{path}"
                done = sh('source tools/again.sh; again git clone "$1" "$2"', self.url, str(tmp / "copy"))
                server.shutdown()
            return done, (tmp / "copy" / ".git").is_dir(), asked, lines(tmp / "waits")

    def test_a_clone_refused_twice_is_made_at_the_third_try(self):
        for refusal in (503, 500, 429, "cut"):
            with self.subTest(refusal):
                done, cloned, _, waits = self.clone(refusal, refusal)
                self.assertEqual((done.returncode, cloned, waits), (0, True, ["5", "10"]), done.stderr)

    def test_a_clone_of_an_address_that_does_not_exist_stops_at_once_and_names_it(self):
        done, cloned, asked, waits = self.clone(path="gone.git")
        self.assertNotEqual(done.returncode, 0)
        self.assertEqual((cloned, len(asked), waits), (False, 1, []))
        self.assertIn(f"[github] ERROR: git clone {self.url}", done.stderr)

    def test_a_host_that_refuses_every_connection_stops_after_the_last_wait(self):
        with socket.socket() as taken, sandbox() as tmp:  # bound and not listening: nobody answers at this port
            taken.bind(("127.0.0.1", 0))
            url = f"http://127.0.0.1:{taken.getsockname()[1]}/repo.git"
            done = sh('source tools/again.sh; again git clone "$1" "$2"', url, str(tmp / "copy"))
            self.assertNotEqual(done.returncode, 0)
            self.assertEqual(lines(tmp / "waits"), ["5", "10", "20", "30"])
            self.assertIn(f"[github] ERROR: git clone {url}", done.stderr)

    def refused_once(self, script, **env):
        """The script with a `git` and a `gh` that refuse each different request once: (process, requests)."""
        with sandbox(git=REFUSE_ONCE, gh=REFUSE_ONCE) as tmp:
            done = subprocess.run([TOOLS / script], cwd=ROOT, capture_output=True, text=True, env=os.environ | {
                "UPSTREAM_DIR": f"{tmp}/upstream", "SERVER_DIR": f"{tmp}/server", "APPS_DIR": f"{tmp}/apps",
                "BRAND_OUT": f"{tmp}/brand"} | env)
            asked = [line.replace(str(tmp), "") for line in lines(tmp / "asked")]
        self.assertTrue(asked)
        self.assertEqual([asked.count(line) for line in asked], [2] * len(asked), done.stderr)
        return done, asked

    def test_the_roster_is_cloned_when_each_clone_is_refused_once(self):
        with tempfile.TemporaryDirectory() as org:
            done, asked = self.refused_once("roster.sh", APS_ORG_ROOT=org)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(len(set(asked)), len(u.catalogue_rows()))

    def test_the_platform_sources_are_fetched_when_each_request_is_refused_once(self):
        with fixture_org(SUITE_ORG) as org:
            done, asked = self.refused_once("fetch-upstream.sh", APS_ORG_ROOT=str(org))
        self.assertEqual(done.returncode, 0, done.stderr)
        # the manuals and the server: clone, fetch, checkout; an app: its branches first
        self.assertEqual(len(set(asked)), 6 + 4 * len(u.store_apps()))

        def app_branch(app):
            return next(re.search(r"--branch (\S+)", a)[1] for a in asked if a.endswith(f" /apps/{app}"))
        self.assertEqual((app_branch("calendar"), app_branch("spreed")), ("stable34", "main"))

    def test_the_brand_clone_is_made_when_it_is_refused_once(self):
        for env in ({}, {"GH_TOKEN": "a"}):
            with self.subTest(env):
                done, _ = self.refused_once("fetch-brand.sh", **env)
                self.assertIn("missing or empty source asset", done.stderr)  # past the clone, which is empty here


class WorkflowDownloadTest(unittest.TestCase):
    def test_every_curl_of_a_workflow_tries_again_and_names_its_address(self):
        found = []
        for path in (ROOT / ".github" / "workflows").glob("*.yml"):
            for job in yaml.safe_load(path.read_text(encoding="utf-8"))["jobs"].values():
                for step in job.get("steps", ()):
                    found += re.findall(r"^\s*curl .*", step.get("run", ""), re.M)
        self.assertEqual(len(found), 4)
        for line in found:
            for option in ("-sSfL", "--retry 5 --retry-connrefused --retry-max-time 40", "%{url}"):
                self.assertIn(option, line)


if __name__ == "__main__":
    unittest.main()
