"""gen-contribuir: the «Contribuir» page is the CONTRIBUTING.md of the build's clone of the `.github` row."""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import load  # noqa: E402

gen = load("gen-contribuir")


class ContribuirTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.org = Path(tmp.name) / "org"
        self.page = Path(tmp.name) / "site" / "_generated" / "contribuir.md"
        self.source = self.org / ".github" / "CONTRIBUTING.md"

    def write_source(self, text: str) -> None:
        self.source.parent.mkdir(parents=True, exist_ok=True)
        self.source.write_text(text, encoding="utf-8")

    def test_the_page_reads_the_clone_file_and_keeps_no_copy(self):
        self.write_source("# Contribuir\n\nPrimera versión.\n")
        gen.link(self.org, self.page)
        self.assertEqual(self.page.read_text(encoding="utf-8"), "# Contribuir\n\nPrimera versión.\n")
        # A change to the clone reaches the page with no second run: the site holds no text of its own.
        self.write_source("# Contribuir\n\nSegunda versión.\n")
        self.assertEqual(self.page.read_text(encoding="utf-8"), "# Contribuir\n\nSegunda versión.\n")

    def test_a_second_build_replaces_the_page(self):
        self.write_source("# Contribuir\n")
        gen.link(self.org, self.page)
        gen.link(self.org, self.page)
        self.assertEqual(self.page.read_text(encoding="utf-8"), "# Contribuir\n")

    def test_a_clone_without_the_file_fails_the_build_and_names_it(self):
        self.org.joinpath(".github").mkdir(parents=True)
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as raised:
            gen.link(self.org, self.page)
        self.assertEqual(raised.exception.code, 1)
        self.assertIn(str(self.source), err.getvalue())
        self.assertFalse(self.page.exists())


if __name__ == "__main__":
    unittest.main()
