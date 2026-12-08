"""fetch-captures (#356): each screen-flagged row's capture, from the newest release that carries it."""

import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import fixture_catalogue, load, run_main  # noqa: E402

fetch = load("fetch-captures")

# Three rows with a screen and one without, whose shot a release carries all the same.
ROWS = [
    {"repo": "IntraVox", "screen": True},
    {"repo": "totem", "screen": True},
    {"repo": "buscador-documental", "screen": True},
    {"repo": "aps-common"},
]
# A hand-made capture of capturas/, which the fetch leaves as it is.
HAND_MADE = {"ia-flujo.png": "hecha a mano"}
BUSCADOR_MISSING = ("AVISO buscador-documental: falta la captura (ninguna versión de APS-Conecta/gestion-aio"
                    " ni de APS-Conecta/buscador-documental lleva buscador-documental.png)")


def release(tag, published_at, *assets):
    """A release as the fetch lists it: its tag, when it was published and its assets' names."""
    return {"tag_name": tag, "published_at": published_at, "assets": list(assets)}


# gestion-aio's test pre-releases: the newest carries the shot set, the one before it none, and an
# older one a set with a shot the newest lacks; listed oldest first, so the order is not the API's.
SUITE = [
    release("v0.0.0-ci.1", "2026-12-01T10:00:00Z", "IntraVox.png", "totem.png", "aps-common.png"),
    release("v0.0.0-ci.3", "2026-12-03T10:00:00Z", "IntraVox.png", "aps-common.png", "gestion-aio.tar.gz"),
    release("v0.0.0-ci.2", "2026-12-02T10:00:00Z", "gestion-aio.tar.gz"),
]
# What GitHub lists today: buscador-documental's only release carries no shot.
WITHOUT_BUSCADOR_SHOT = {
    "APS-Conecta/gestion-aio": SUITE,
    "APS-Conecta/buscador-documental": [release("v0.1.0", "2026-10-24T14:35:11Z", "buscador_documental.tar.gz")],
}


def fetched(releases):
    """fetch-captures over ROWS, with `releases` (repository → its releases) as what GitHub lists:
    (exit code, what it printed, capturas/ as file name → content). A download writes the
    repository, the tag and the asset it was asked for."""
    with fixture_catalogue(ROWS, {f"capturas/{name}": text for name, text in HAND_MADE.items()}) as root:
        captures = root / "capturas"
        with mock.patch.object(fetch, "CAPTURES", captures), \
                mock.patch.object(fetch, "releases", lambda repo: releases.get(repo, [])), \
                mock.patch.object(fetch, "download", lambda repo, tag, asset, path: path.write_text(f"{repo} {tag} {asset}")):
            code, out = run_main(fetch.main, [])
        return code, out, {p.name: p.read_text() for p in captures.iterdir()}


class FetchCapturesTest(unittest.TestCase):
    def test_each_flagged_row_takes_its_shot_from_the_newest_release_that_carries_it(self):
        code, out, files = fetched(WITHOUT_BUSCADOR_SHOT)
        self.assertEqual(files, {
            "intravox.png": "APS-Conecta/gestion-aio v0.0.0-ci.3 IntraVox.png",
            "totem.png": "APS-Conecta/gestion-aio v0.0.0-ci.1 totem.png",
            **HAND_MADE,
        })
        self.assertEqual(code, 0)

    def test_a_flagged_row_no_release_carries_is_reported_and_fails_nothing(self):
        code, out, files = fetched(WITHOUT_BUSCADOR_SHOT)
        self.assertIn(BUSCADOR_MISSING, out.splitlines())
        self.assertNotIn("buscador-documental.png", files)
        self.assertIn("[fetch-captures] 3 fila(s) con screen: true; 2 captura(s), 1 sin versión que la lleve",
                      out.splitlines())
        self.assertEqual(code, 0)

    def test_buscador_documentals_shot_comes_from_its_own_release(self):
        buscador = [release("v1.2.0", "2026-12-04T10:00:00Z", "buscador_documental.tar.gz", "buscador-documental.png")]
        code, out, files = fetched({"APS-Conecta/gestion-aio": SUITE, "APS-Conecta/buscador-documental": buscador})
        self.assertEqual(files["buscador-documental.png"], "APS-Conecta/buscador-documental v1.2.0 buscador-documental.png")
        self.assertNotIn(BUSCADOR_MISSING, out.splitlines())
        self.assertIn("[fetch-captures] 3 fila(s) con screen: true; 3 captura(s), 0 sin versión que la lleve",
                      out.splitlines())


if __name__ == "__main__":
    unittest.main()
