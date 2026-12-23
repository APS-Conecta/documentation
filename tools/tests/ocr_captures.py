# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""`check-structure --captures` on the planted picture. Needs tesseract with its Spanish data, so
`make test` does not discover this file: `make capture-check` runs it."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import load, run_main  # noqa: E402

cs = load("check-structure")
SAMPLE = Path(__file__).resolve().parent / "samples" / "capture.png"


class CaptureSampleTest(unittest.TestCase):
    def test_an_added_capture_fails_and_the_base_and_removed_ones_are_not_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
                               cwd=root, check=True, capture_output=True)

            (root / "capturas").mkdir()
            git("init", "-q")
            for name in ("old.png", "gone.png"):
                shutil.copy(SAMPLE, root / "capturas" / name)
            git("add", ".")
            git("commit", "-q", "-m", "base")
            git("rm", "-q", "capturas/gone.png")
            shutil.copy(SAMPLE, root / "capturas" / "new.png")
            git("add", ".")
            git("commit", "-q", "-m", "head")
            with mock.patch.object(cs, "REPO_ROOT", root):
                code, out = run_main(cs.main, ["--captures", "HEAD^"])
        self.assertEqual(code, 1)
        self.assertEqual(out.splitlines(), [
            "ERROR capturas/new.png: muestra un RUT",
            "ERROR capturas/new.png: muestra «Nadie puede decidir tus solicitudes»",
            "ERROR capturas/new.png: muestra «todavía no completa tu ficha»",
            "ERROR capturas/new.png: muestra «Completar ficha»",
            "[check-structure] 1 captura(s); 4 problema(s)",
        ])


if __name__ == "__main__":
    unittest.main()
