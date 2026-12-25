# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""conf.py's link check settings, run by Sphinx's own checker against a local host that limits requests."""

import runpy
import tempfile
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from unittest import mock

from sphinx.application import Sphinx
from sphinx.builders import linkcheck

CONF = runpy.run_path(str(Path(__file__).resolve().parents[2] / "conf.py"))
SETTINGS = {name: value for name, value in CONF.items() if name.startswith("linkcheck_")}
SCALE = 1000  # every wait of the checker is a thousandth of the real one


def check(paths, limited=0):
    """Check the links to `paths` on a host that answers 429 to its first `limited` requests, then 404 to
    /gone and 200 to the rest: the build's exit code and the checker's report."""
    left = iter(range(limited))

    class Host(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(429 if next(left, None) is not None else 404 if self.path == "/gone" else 200)
            self.send_header("Content-Length", "0")
            self.end_headers()

        do_HEAD = do_GET

        def log_message(self, *args):
            pass

    settings = SETTINGS | {
        "linkcheck_rate_limit_timeout": SETTINGS.get("linkcheck_rate_limit_timeout", 300) / SCALE}
    with (ThreadingHTTPServer(("127.0.0.1", 0), Host) as server, tempfile.TemporaryDirectory() as tmp,
          mock.patch.object(linkcheck, "DEFAULT_DELAY", linkcheck.DEFAULT_DELAY / SCALE),
          mock.patch.object(linkcheck, "QUEUE_POLL_SECS", linkcheck.QUEUE_POLL_SECS / SCALE)):
        Thread(target=server.serve_forever, daemon=True).start()
        src = Path(tmp)
        (src / "index.rst").write_text("Links\n=====\n\n" + "".join(
            f"* http://127.0.0.1:{server.server_port}{path}\n" for path in paths), encoding="utf-8")
        app = Sphinx(src, None, src / "_out", src / "_dt", "linkcheck", confoverrides=settings,
                     status=None, warning=None)
        app.build()
        server.shutdown()
        return app.statuscode, (src / "_out" / "output.txt").read_text(encoding="utf-8")


class LinkcheckTest(unittest.TestCase):
    def test_a_link_that_answers_429_for_a_while_passes(self):
        self.assertEqual(check(["/page"], limited=7), (0, ""))

    def test_a_429_to_every_worker_at_once_passes(self):
        self.assertEqual(check([f"/page-{n}" for n in range(6)], limited=7), (0, ""))

    def test_a_link_that_always_answers_429_fails(self):
        code, report = check(["/page"], limited=10**6)
        self.assertEqual(code, 1)
        self.assertRegex(report, r"\[broken\] \S+/page: 429 ")

    def test_a_link_that_is_gone_fails_on_a_host_that_limits(self):
        code, report = check(["/page", "/gone"], limited=2)
        self.assertEqual(code, 1)
        self.assertRegex(report, r"\A.*\[broken\] \S+/gone: 404 .*\n\Z")


if __name__ == "__main__":
    unittest.main()
