# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
# Every git and gh command of a script that sources this file runs again when GitHub refuses it (`run`, tools/github.py).
git() { python3 "${BASH_SOURCE[0]%/*}/github.py" git "$@"; }
gh() { python3 "${BASH_SOURCE[0]%/*}/github.py" gh "$@"; }
