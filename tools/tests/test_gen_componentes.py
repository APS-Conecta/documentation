# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""gen-componentes names the Nextcloud version the suite's own image ships."""

import contextlib
import io
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import SUITE_DOCKERFILE, fixture_org, load  # noqa: E402

gc = load("gen-componentes")

NEXTCLOUD_ROW = {"name": "Nextcloud Server", "kind": "image", "id": "nextcloud",
                 "upstream": "https://github.com/nextcloud/server", "licence": "AGPL-3.0-or-later"}


def table(image_dockerfile):
    """The components table main() writes for a suite whose image has `image_dockerfile` and builds on
    upstream's 34.0.5."""
    files = {
        "componentes.yml": yaml.safe_dump({"components": [NEXTCLOUD_ROW]}),
        "catalogo.yml": yaml.safe_dump({"repos": []}),
        "gestion-aio/php/containers.json": json.dumps({"aio_services_v1": [{"image": "ghcr.io/aps-conecta/gestion-nextcloud"}]}),
        "gestion-aio/aps/provisionador/apps.json": "[]",
        "gestion-aio/Containers/nextcloud/Dockerfile": "ENV NEXTCLOUD_VERSION=34.0.5\n",
        SUITE_DOCKERFILE: image_dockerfile,
    }
    with fixture_org(files) as root, mock.patch.object(gc, "ROOT", root), contextlib.redirect_stdout(io.StringIO()):
        gc.main()
        return (root / "_generated" / "componentes.md").read_text(encoding="utf-8")


class NextcloudVersionTest(unittest.TestCase):
    def test_the_table_names_the_version_of_the_suites_image(self):
        self.assertIn("| 34.0.7 |", table("FROM upstream\nENV NEXTCLOUD_VERSION=34.0.7\n"))

    def test_an_image_without_the_version_line_fails_and_names_the_file(self):
        with self.assertRaisesRegex(SystemExit, SUITE_DOCKERFILE):
            table("FROM upstream\n# ENV NEXTCLOUD_VERSION=34.0.7\n")
