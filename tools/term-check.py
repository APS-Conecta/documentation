#!/usr/bin/env python3
"""term-check — one Spanish across the site (iniciativa scribe, S5).

Fails on:
- a variant glosario.yml lists under `evitar` (terms and tecnicos), anywhere in prose;
- an {upstream} block whose upstream section uses a `tecnicos` term the block does not carry in
  its approved form `es` (`re`, when given, is how the English term is matched);
- «usted», «Ud.» or vosotros (upstreamlib.REGISTER): the site speaks «tú» (APS-Conecta/.github#30), on
  every paragraph, an official Transifex msgstr included (upstream-fidelity then stops demanding that
  msgstr verbatim: upstreamlib.off_register);
- a page paragraph that reads as English (upstreamlib.reads_english): the site is Spanish, so a
  paragraph of usuario/, administracion/, desarrollo/, proyecto/, aviso.md or README.md that an
  English paragraph displaced fails the build — dated history (proyecto/novedades) is excluded.
Prose excludes code, roles ({guilabel} is the interface's own wording), URLs and «quoted» text
(a message or an example someone types): upstreamlib.prose / style_problems.

`--readmes` reads each catalogue row's README instead (check_readme: the `evitar` variants, the
register and English paragraphs) and reports per repo through upstreamlib.readme_pass, failing on
any finding; it needs no upstream clone. `--readme <repo> <file>` reads that one file as the
README of the repo's row.

    python3 tools/term-check.py [page.md …]
    python3 tools/term-check.py --readmes
    python3 tools/term-check.py --readme aps-common ../aps-common/README.md
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import upstreamlib as u  # noqa: E402

AUDIENCES = ("usuario", "administracion", "desarrollo")
prose = u.prose  # the tests and the corpus tools read prose the way the gate does


def check_page(text: str, gl: dict, source_of) -> list[str]:
    """source_of(block) → (upstream section RST, official catalog msgid → msgstr) for a block with a doc."""
    found = [p for para in u.myst_paragraphs(text) for p in u.style_problems(para, gl)]
    for block in u.blocks(text):
        section, cat = source_of(block) if block["doc"] else ("", {})
        found += [p for para in u.myst_paragraphs(block["content"]) for p in u.style_problems(para, gl)]
        # upstream prose as the Spanish side reads its own: no code, roles or quoted text
        up = " ".join(x for x in u.rst_paragraphs(section) if x not in cat)  # an official translation is the translators'
        up = re.sub(r"``.+?``|:[\w:-]+:`[^`]*`|`[^`<]*`(?!_)|\"[^\"\n]*\"|“[^”]*”|\*\*[^*]+\*\*", " ", up)  # **label**
        es = " ".join(prose(p) for p in u.myst_paragraphs(block["content"]) + [h for _, h in u.myst_headings(block["content"])])
        for t in (t for t in gl.get("tecnicos", []) if "en" in t):
            en = re.compile(r"(?<![\w-])" + (t.get("re") or re.escape(t["en"]) + "(?:s|es)?") + r"(?![\w-])", re.I)
            if en.search(up) and not re.search(r"(?<!\w)" + re.escape(t["es"]), es, re.I):
                found.append(f"block line {block['line']}: upstream says «{t['en']}», the block lacks «{t['es']}» (glosario.yml)")
    return found


def check_english(text: str) -> list[str]:
    """Paragraphs that read as English: this site is Spanish, and a paragraph displaced by
    its English original is a regression. «quoted» text and italics stay excluded (prose)."""
    return [
        f"párrafo en inglés: «{para.strip().splitlines()[0][:120]}»"
        for para in u.myst_paragraphs(text)
        if u.reads_english(para)
    ]


def check_readme(text: str, gl: dict) -> list[str]:
    """A catalogue README in the site's Spanish (APS-Conecta/.github#22): no `evitar` variant, no
    «usted», «Ud.» or vosotros, no paragraph that reads as English; code excluded. A README weaves no
    upstream text, so a block it quotes is read without a source."""
    return check_page(text, gl, lambda block: ("", {})) + check_english(text)


def main(argv: list[str]) -> int:
    gl = yaml.safe_load((u.ROOT / "glosario.yml").read_text(encoding="utf-8"))
    if argv == ["--readmes"] or argv[:1] == ["--readme"]:
        return 1 if u.readme_pass("term-check", lambda row, text: check_readme(text, gl), argv) else 0
    updir, cfg = u.upstream_dir(), u.config()
    if not (updir / ".git").exists():
        print(f"[term-check] no upstream clone at {updir} — run make upstream", file=sys.stderr)
        return 2

    def source_of(block):
        source = u.show(updir, block["sha"], block["doc"])
        return u.rst_section(source, block["anchor"]), u.catalog(updir, block["doc"], cfg)

    paths = [Path(a) for a in argv] or sorted(p for a in AUDIENCES for p in (u.ROOT / a).rglob("*.md"))
    # La pasada de idioma cubre también proyecto/ (los novedades, historia fechada, quedan fuera)
    # y los dos archivos raíz que se publican: aviso.md y README.md.
    lang_paths = paths if argv else sorted(
        set(paths)
        | set((u.ROOT / "proyecto").rglob("*.md"))
        | {u.ROOT / "aviso.md", u.ROOT / "README.md"}
    )
    lang_paths = [p for p in lang_paths if "proyecto/novedades" not in p.as_posix() and p.is_file()]
    n = 0
    for path in paths:
        for problem in check_page(path.read_text(encoding="utf-8"), gl, source_of):
            print(f"ERROR {path.relative_to(u.ROOT) if path.is_absolute() else path}: {problem}")
            n += 1
    for path in lang_paths:
        for problem in check_english(path.read_text(encoding="utf-8")):
            print(f"ERROR {path.relative_to(u.ROOT) if path.is_absolute() else path}: {problem}")
            n += 1
    print(f"[term-check] {len(paths)} página(s), {len(lang_paths)} de idioma; {n} problema(s)")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
