# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""gen-mapa reads each checkout under APS_ORG_ROOT and leaves it byte-identical, while graphify still applies the
generator's ignore set."""

import contextlib
import io
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import fixture_catalogue, load, u  # noqa: E402

gm = load("gen-mapa")

FILES = {
    "fixture/lib/alpha.py": "def alpha():\n    return 1\n",
    # showcases/ is in IGNORE_PATTERNS and not in graphify's own noise list: only the ignore set keeps it out.
    "fixture/showcases/beta.py": "def beta():\n    return 2\n",
}

# The fixture commit's identity: a CI runner has none.
IDENTITY = ("-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "-c", "commit.gpgsign=false")


def tree_bytes(root):
    """Every path under `root`, .git included: a file's bytes, None for a directory."""
    return {str(p.relative_to(root)): p.read_bytes() if p.is_file() else None for p in root.rglob("*")}


class CleanCheckoutTest(unittest.TestCase):
    def test_a_map_build_leaves_the_checkout_byte_identical(self):
        with fixture_catalogue([{"repo": "fixture", "kind": "shared-library"}], FILES) as root:
            checkout = root / "fixture"
            for args in (["init", "-q"], ["add", "."], [*IDENTITY, "commit", "-q", "-m", "fixture"]):
                u.git(checkout, *args)
            before = tree_bytes(checkout)
            out = root / "_generated"
            with mock.patch.multiple(gm, CATALOGO=root / "catalogo.yml", OUT_BASE=out / "mapa",
                                     BLOB_SEED=out / "linkcheck-blob.txt"), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(gm.main([]), 0)
            self.assertEqual(sorted(tree_bytes(checkout).keys() ^ before.keys()), [])
            self.assertEqual(tree_bytes(checkout), before)
            self.assertEqual(u.git(checkout, "status", "--porcelain", "--ignored", "--untracked-files=all"), "")
            graph = json.loads((out / "mapa" / "fixture" / "graph.json").read_text(encoding="utf-8"))
            sources = {n.get("source_file") for n in graph["nodes"]}
            self.assertIn("lib/alpha.py", sources)
            self.assertNotIn("showcases/beta.py", sources)


if __name__ == "__main__":
    unittest.main()
