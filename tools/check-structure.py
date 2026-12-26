#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""check-structure — every page under the site dirs is typed and skeleton-correct.

A standard-library port of repo-docs' `site-structure` rule (scribe Q24), without
the opt-in marker this repo never needed: the site is what the rule types, so it
always runs. What one page owes: front matter (`tipo`, `audiencia`, `apps`,
`resumen`), `audiencia` equal to its directory, `apps` naming catalog rows, a
`resumen` of at most 160 characters, and the H2 skeleton of its `tipo` — or of
its `esqueleto` override — in order, required ones present, nothing beside them.
index.md pages owe no skeleton; headings inside fences are examples or a woven block's own
structure, never the page's. On every page with «En APS Conecta Gestión», Nextcloud's text comes
after it, under «Manual de la plataforma base».

Imprime `ERROR <archivo>: <mensaje>` por hallazgo y sale 1 con cualquiera. The shapes live
in SITE_STRUCTURE (the profile constant); the craft that reads them lives here.

`--readmes` reads each catalogue row's README instead (readme_problems: the README shape of
APS-Conecta/.github#22, its capture and its images) and reports per repo through
upstreamlib.readme_pass, failing on any finding. `--readme <repo> <file>` reads that one file as
the README of the repo's row.

`--captures <base>` reads with tesseract the text of each capturas/*.png added or changed since the
merge base with <base>, and fails on a RUT or on a phrase of tools/capture-phrases.txt.

    python3 tools/check-structure.py [page.md …]
    python3 tools/check-structure.py --readmes
    python3 tools/check-structure.py --readme aps-common ../aps-common/README.md
    python3 tools/check-structure.py --captures origin/main
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# The two parts of a page that holds Nextcloud's text and the suite's own, in this order.
APS_PART = "En APS Conecta Gestión"
NEXTCLOUD_PART = "Manual de la plataforma base"

# The site_structure shapes of .github/profiles/aps-conecta.json, as a constant: the
# profile is part of the retired repo-docs footprint, and this port owns the shapes.
# '?'-prefixed H2s are optional; the rest are required, in order, nothing else beside.
SITE_STRUCTURE = {
    "dirs": ["usuario/", "administracion/", "desarrollo/", "proyecto/"],
    "keys": ["tipo", "audiencia", "apps", "resumen"],
    "tipos": ["tutorial", "guia", "referencia", "explicacion"],
    "resumen_max": 160,
    "catalog": "catalogo.yml",
    "skeleton_exempt": ["index.md"],
    "skeletons": {
        "guia": ["?Objetivo", "Requisitos", "Pasos", "?Qué datos guarda", "?Verificación", "?Problemas frecuentes"],
        "tutorial": ["Objetivo", "Requisitos", "Recorrido", "Resultado"],
        "referencia": ["Resumen", "Tabla", "?Notas"],
        "explicacion": ["Contexto", "Diseño", "Compromisos y límites"],
    },
    "overrides": {
        "plataforma": ["Resumen", f"?{APS_PART}", f"?{NEXTCLOUD_PART}"],
        "borrador": ["Resumen", "?Secciones previstas"],
        "contratos": [
            "Propósito y diseño",
            "?Contratos de componentes y API",
            "?Transiciones de estado",
            "?Taxonomía de errores",
            "?Concurrencia e invariantes",
            "?Dominios de fallo",
            "Deuda técnica y límites",
            "?Preparar el entorno",
            "?Cambiar",
            "?Probar",
            "?Publicar",
            "?Corregir una falla",
        ],
        "problemas": ["Pedir ayuda", "Buscar por síntoma"],
        "novedades": [],  # the page is its include: tools/gen-novedades.py writes every heading
    },
}

# «The guide rules» of desarrollo/documentation.md: about 2,000 words of our own text per page.
WORDS_MAX = 2000

# Front matter is the LEADING `---` block only: `\A` anchors at byte zero and the pattern is
# only ever matched, never searched, so a `tipo: guia` block quoted mid-page as an example types
# nothing — the page does not declare it about itself. Three regexes, not a YAML parser: stdlib
# only, and the shapes under check are one key and one heading.
FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---[ \t]*\n?", re.S)
FM_LINE = re.compile(r"^([a-z_]+):[ \t]*(.*?)[ \t]*$", re.M)
H2 = re.compile(r"^##[ \t]+(.+?)[ \t]*#*[ \t]*$")

# THE single accent-fold seam: every comparison that must read «Documentación» and
# «Documentacion» as the same word folds through here. Accents are typography, not identity —
# but identity only for COMPARISON; facts record the text as written.
_ACCENTS = str.maketrans("áéíóúñü", "aeiounu")


def _fold(text: str) -> str:
    return text.lower().translate(_ACCENTS)


FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})(.*)$")


def _fence_walk(lines):
    """(line, fenced, code, quoted) per line, fences nesting the CommonMark way: a fence closes only on
    the same character, at least as long, with nothing after it; a fence opens inside a MyST
    directive fence (```{name}), never inside a code fence. `fenced`: inside any fence, or a
    fence line itself. `code`: inside a code fence, or a fence line — a directive's text is
    markup, so a woven `{upstream}` block reads as prose while the code it holds does not."""
    stack = []
    for ln in lines:
        m = FENCE.match(ln)
        if m and stack and m.group(1)[0] == stack[-1][0][0] \
                and len(m.group(1)) >= len(stack[-1][0]) and not m.group(2).strip():
            stack.pop()
            yield ln, True, True, any(info.startswith("{upstream}") for _, info in stack)
        elif m and (not stack or stack[-1][1].startswith("{")):
            stack.append((m.group(1), m.group(2).strip()))
            yield ln, True, True, any(info.startswith("{upstream}") for _, info in stack)
        else:
            yield ln, bool(stack), any(not info.startswith("{") for _, info in stack), \
                any(info.startswith("{upstream}") for _, info in stack)


def _sections(body: str) -> list:
    """[H2, whether it holds an `{upstream}` block] per section; the text above the first H2 is
    the section `""`. Only an H2 outside fenced blocks opens one: a heading inside a code block
    is an example, and one inside a directive fence (a woven `{upstream}` block) is that block's own structure. Fences
    nest the CommonMark way — a fence closes only on the same character, at least as long,
    with nothing after it — so a 4-backtick directive may hold 3-backtick code."""
    out = [["", False]]
    for ln, fenced, _, quoted in _fence_walk(body.split("\n")):
        if not fenced and (hm := H2.match(ln)):
            out.append([hm.group(1), False])
        out[-1][1] |= quoted
    return out


def _h2s(body: str) -> list:
    return [h for h, _ in _sections(body)[1:]]


def catalog_repos() -> list:
    """Repo slugs of catalogo.yml, the site's catalog."""
    cat = REPO_ROOT / SITE_STRUCTURE["catalog"]
    if not cat.is_file():
        return []
    return re.findall(r"^\s*-\s*repo:\s*([A-Za-z0-9._-]+)\s*$", cat.read_text(errors="replace"), re.M)


def problems(rel: str, text: str, catalog: list) -> list:
    """What one page under the site dirs owes (scribe Q24): typed front matter whose audiencia
    is its directory, and an H2 skeleton chosen by tipo (or the esqueleto override) whose
    headings appear in order, required ones present, nothing else beside them."""
    cfg = SITE_STRUCTURE
    m = FRONT_MATTER.match(text)
    if not m:
        return ["sin encabezado"]
    fm = dict(FM_LINE.findall(m.group(1)))
    missing = [k for k in cfg["keys"] if not fm.get(k)]
    if missing:
        return [f"al encabezado le falta {", ".join(missing)}"]
    out = []
    if fm["tipo"] not in cfg["tipos"]:
        out.append(f"tipo '{fm['tipo']}' no es uno de {', '.join(cfg['tipos'])}")
    top = rel.split("/", 1)[0]
    if fm["audiencia"] != top:
        out.append(f"audiencia '{fm['audiencia']}' no coincide con el directorio '{top}'")
    if not (fm["apps"].startswith("[") and fm["apps"].endswith("]")):
        out.append("apps debe ser una [lista]")
    elif catalog:
        apps = [a.strip() for a in fm["apps"][1:-1].split(",") if a.strip()]
        out += [f"apps nombra '{a}', que no está en el catálogo" for a in apps if a not in catalog]
    if fm.get("version") and not fm.get("perfil"):
        out.append("version exige perfil")
    if len(fm["resumen"]) > cfg["resumen_max"]:
        out.append(f"resumen de {len(fm['resumen'])} caracteres (máximo {cfg['resumen_max']})")
    sections = _sections(text[m.end():])
    folded = [_fold(h) for h, _ in sections]
    aps, nextcloud = _fold(APS_PART), _fold(NEXTCLOUD_PART)
    if aps in folded and any(quoted and (folded[i] != nextcloud or i < folded.index(aps))
                             for i, (_, quoted) in enumerate(sections)):
        out.append(f"el texto de Nextcloud va bajo «{NEXTCLOUD_PART}», después de «{APS_PART}»")
    if rel.rsplit("/", 1)[-1] in cfg["skeleton_exempt"]:
        return out
    if "esqueleto" in fm:
        if fm["esqueleto"] not in cfg["overrides"]:
            return out + [f"esqueleto '{fm['esqueleto']}' no es uno de {', '.join(cfg['overrides'])}"]
        name, shape = fm["esqueleto"], cfg["overrides"][fm["esqueleto"]]
    elif fm["tipo"] in cfg["skeletons"]:
        name, shape = fm["tipo"], cfg["skeletons"][fm["tipo"]]
    else:
        return out
    names = [h.lstrip("?") for h in shape]
    got = [h for h, _ in sections[1:]]
    out += _order_problems(got, names, name)
    have = {_fold(h) for h in got}
    out += [f"esqueleto H2 de {name}: falta '{n}'"
            for n, raw in zip(names, shape) if not raw.startswith("?") and _fold(n) not in have]
    return out


def word_warnings(rel: str, text: str) -> list:
    """The page's own words above WORDS_MAX, as one warning: front matter and the text of a
    `{upstream}` block (Nextcloud's, not ours) are not counted."""
    m = FRONT_MATTER.match(text)
    body = text[m.end():] if m else text
    n = sum(len(ln.lstrip("#").split()) for ln, _, _, quoted in _fence_walk(body.split("\n")) if not quoted)
    return [f"{n} palabras propias (máximo {WORDS_MAX})"] if n > WORDS_MAX else []


def _order_problems(got: list, names: list, name: str) -> list:
    """Each H2 of `got` one of `names` (accents folded) and in their order."""
    folded = [_fold(n) for n in names]
    out, pos = [], -1
    for h in got:
        if _fold(h) not in folded:
            out.append(f"H2 '{h}' no pertenece al esqueleto {name}")
            continue
        i = folded.index(_fold(h))
        if i < pos:
            out.append(f"H2 '{h}' está desordenado para {name} ({', '.join(names)})")
        pos = max(pos, i)
    return out


# The README shape of APS-Conecta/.github#22, whose rule is the «Idioma y registro» section of
# desarrollo/documentation.md: each H2 may be dropped when it does not apply, never renamed or
# reordered; a fork landing (its row's `readme` is FORK_LANDING) adds «Proyecto original».
README_SECTIONS = ["Qué hace", "Estructura", "Requisitos", "Instalación", "Inicio rápido de desarrollo",
                   "Publicación de versiones", "Documentación", "Licencia"]
FORK_LANDING = ".github/README.md"
FORK_SECTIONS = README_SECTIONS[:-1] + ["Proyecto original"] + README_SECTIONS[-1:]
# A published capture: a file of capturas/, which `make html` publishes under _images/ (the
# frozen set, hand-renewed when a screen truly changes (#474)).
CAPTURES_DIR = "capturas"
CAPTURES = REPO_ROOT / CAPTURES_DIR
CAPTURES_URL = "https://aps-conecta.github.io/documentation/_images/"

# Images as GitHub renders them: Markdown `![alt](src "title")` or `![alt][ref]`, and HTML
# `<img src>`. A badge is an image inside a link (Markdown or `<a>`), so it is no image here.
LINK_TARGET = r"(?:\(\s*<?([^)\s>]+)>?[^)]*\)|\[([^\]]*)\])"  # `(src "title")` or `[ref]`
MD_IMAGE = r"!\[[^\]]*\]" + LINK_TARGET
HTML_IMAGE = r"<img\b[^>]*?\bsrc\s*=\s*[\"']([^\"']+)[\"'][^>]*>"
IMAGE = re.compile(MD_IMAGE + "|" + HTML_IMAGE, re.I)
BADGE = re.compile(r"\[\s*" + MD_IMAGE + r"\s*\]" + LINK_TARGET + r"|<a\b[^>]*>\s*" + HTML_IMAGE + r"\s*</a>", re.I)


def _images(text: str) -> list:
    """The src of each image outside code that is not a badge; `![alt][ref]` reads its
    `[ref]: src` definition."""
    # PyYAML: imported on the README path only, so the page pass stays stdlib-only
    import upstreamlib as u
    prose = "\n".join(ln for ln, fenced, _, _ in _fence_walk(text.split("\n")) if not fenced)
    prose = BADGE.sub(" ", u.MYST_SPAN.sub(" ", prose))
    refs = {ref.lower(): src for ref, src in u.LINK_DEFINITION.findall(prose)}
    return [inline or html or refs.get(ref.lower(), f"[{ref}]") for inline, ref, html in IMAGE.findall(prose)]


def readme_problems(row: dict, text: str, captures: set) -> list:
    """What one catalogue README owes (APS-Conecta/.github#22): H2s of the README shape (the
    fork landing's on a FORK_LANDING row), spelled as the shape spells them and in its order; a
    capture on a `screen: true` row; and each image that is no badge served from the captures."""
    # PyYAML: imported on the README path only, as in _images
    import upstreamlib as u
    fork = row.get("readme") == FORK_LANDING
    names = FORK_SECTIONS if fork else README_SECTIONS
    got = _h2s(text)
    out = _order_problems(got, names, "README de fork" if fork else "README")
    out += [f"H2 '{h}' renombra '{n}'" for h in got for n in names if h != n and _fold(h) == _fold(n)]
    images = _images(text)
    if u.has_screen(row) and not images:
        out.append("falta la captura de pantalla (la fila lleva screen: true)")
    out += [f"la imagen '{src}' no es una captura publicada del sitio ({CAPTURES_URL}<archivo de capturas/>)"
            for src in images if not (src.startswith(CAPTURES_URL) and src[len(CAPTURES_URL):] in captures)]
    return out


PHRASES_FILE = Path(__file__).resolve().parent / "capture-phrases.txt"
# 12.345.678-9 or 12345678-K, the dots optional and the dash free to break a line
RUT = re.compile(r"(?<!\d)(?<!\d\.)\d{1,2}\.?\d{3}\.?\d{3} ?[-–—] ?[\dk](?![\da-z])")


def capture_phrases() -> list:
    return [ln.strip() for ln in PHRASES_FILE.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")]


def capture_findings(text: str, phrases: list) -> list:
    """What a picture's text may not show; the RUT's value is personal data and is never repeated."""
    flat = " ".join(_fold(text).split())
    return (["un RUT"] if RUT.search(flat) else []) + [f"«{p}»" for p in phrases if _fold(p) in flat]


def check_captures(base: str) -> int:
    """Reads only the captures added or changed since the merge base, so no capture means no tesseract."""
    def run(*cmd):
        return subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True, check=True).stdout

    files = run("git", "diff", "-z", "--name-only", "--diff-filter=d", f"{base}...HEAD", "--",
                f"{CAPTURES_DIR}/*.png").split("\0")[:-1]
    phrases = capture_phrases()
    n = 0
    for rel in files:
        for found in capture_findings(run("tesseract", rel, "stdout", "-l", "spa"), phrases):
            print(f"ERROR {rel}: muestra {found}")
            n += 1
    print(f"[check-structure] {len(files)} captura(s); {n} problema(s)")
    return 1 if n else 0


def tracked_pages() -> list:
    """The tracked .md files under the site dirs (git ls-files): never a straggler."""
    dirs = tuple(SITE_STRUCTURE["dirs"])
    out = subprocess.run(["git", "ls-files", "*.md"], cwd=REPO_ROOT, capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"[check-structure] git ls-files failed: {out.stderr.strip()}")
    return [f for f in out.stdout.splitlines() if f.startswith(dirs)]


def main(argv: list[str]) -> int:
    if argv == ["--readmes"] or argv[:1] == ["--readme"]:
        # PyYAML: the page pass stays stdlib-only, as the docs job runs it on the bare runner Python
        import upstreamlib as u
        captures = {p.name for p in CAPTURES.iterdir()}
        return 1 if u.readme_pass("check-structure", lambda row, text: readme_problems(row, text, captures), argv) else 0
    if argv[:1] == ["--captures"]:
        return check_captures(argv[1])
    files = argv or tracked_pages()
    catalog = catalog_repos()
    n = w = 0
    for rel in files:
        text = (REPO_ROOT / rel).read_text(errors="replace")
        for msg in problems(rel, text, catalog):
            print(f"ERROR {rel}: {msg}")
            n += 1
        for msg in word_warnings(rel, text):
            print(f"WARN {rel}: {msg}")
            w += 1
    print(f"[check-structure] {len(files)} página(s); {n} problema(s); {w} aviso(s)")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
