<!-- aps-agent-rules: start 683480799c1ec8bc422e3ac1b5788e418bba62ff; generated, edit in APS-Conecta/.github -->
<!-- SPDX-FileCopyrightText: 2026 APS Conecta -->
<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->

# AGENTS.md: APS-Conecta/documentation

These shared rules are written once in APS-Conecta/.github. The rules of this repo alone sit under "This repo", below the block.

- Language: code, identifiers, comments, tests, commits, PRs and issues are English. Text a person reads is Spanish (es-CL) in «tú». Domain terms keep the spelling `CONTEXT.md` gives them.
- Names: a shipped table, column, route, operation id or API field is never renamed; anything else is renamed only in code the change already touches.
- Change: the smallest change that fixes the root cause. DRY, KISS, YAGNI, SOLID.
- Gate: before a PR, run what CI runs (the "This repo" section lists the commands). A step not run is named in the PR, never reported as passed. Never weaken a gate; fix the input.
- Never hand-edit lockfiles, generated files, or dependency lists outside a ticket that names the dependency.
- One ticket per PR, holding every change its description claims; under 50 lines of hand-written source (generated output and upstream syncs excluded).
- Commits and PR titles: English Conventional Commits; trailer `Assisted-by: <agent>:<model>`; author = the identity of `main`'s commits; no `Signed-off-by`; never force-push `main`.
- New files carry SPDX headers (`2026 APS Conecta`, `AGPL-3.0-or-later`).
- Secrets never appear on a command line or in a log.
- Security work starts with the repo's threat model when it has one.
- Cross-repo citations: `APS-Conecta/<repo>#N` and `<repo>#ADR-NNNN`.
- Agent skills: issues on GitHub (`APS-Conecta/documentation`) through `gh`, see `docs/agents/issue-tracker.md`; canonical triage labels, see `docs/agents/triage-labels.md`; `CONTEXT.md` plus `docs/adr/`, see `docs/agents/domain.md`.
- `docs/agents/` and `.github/workflows/aps-agent-rules.yml` are rendered with this block from APS-Conecta/.github: edit them there.
<!-- aps-agent-rules: end -->

## This repo

# AGENTS.md — documentation

Gate: what `.github/workflows/build.yml` runs — actionlint, then `make html test fidelity
term-check readme-check rebrand-check linkcheck check-site` — plus `make structure` (the `docs` workflow).
`APS_ORG_ROOT=<dir> tools/roster.sh` clones the roster (every `catalogo.yml` repository) there;
run the gate with that `APS_ORG_ROOT`, `SUITE_SRC=$APS_ORG_ROOT/gestion-aio` and `gh`
authenticated. A step you could not run is named in the pull request.

- **Standards:** the org's code rules are the site's [«Estándares de código»](desarrollo/estandares-de-codigo.md) page.
- **Seams:** a test lives at the site's own gates, `build` and `docs`: a change is proven by the check that would fail without it. A pull request names the seam its test lives at; a test at any other seam is a review finding.

## Commits

- Commits and pull request titles: English Conventional Commits, as `desarrollo/documentation.md` («Idioma y registro») sets.
- Author: the identity of `main`'s commits (`git log -1 --format='%an <%ae>' origin/main`), never the machine's.
- Trailer: `Assisted-by: <agent>:<model>`, such as `claude-code:claude-opus-5-5`.
- Once per clone: `git config core.hooksPath .githooks`, the secrets hook.

## Agent skills

### Issue tracker

GitHub Issues on `APS-Conecta/documentation`, via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Canonical vocabulary, unmodified: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`,
`wontfix`. All five exist on the repo. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: the vocabulary is `glosario.yml` (`make term-check`); `CONTEXT.md`, `GLOSSARY.md`
and `docs/adr/` are added only together with a `conf.py` `exclude_patterns` entry. See
`docs/agents/domain.md`.
