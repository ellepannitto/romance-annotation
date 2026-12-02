#!/usr/bin/env python3
"""
Pure-Python (stdlib only) Docsify documentation updater for romance-annotation.

By default, ONLY refreshes the auto-generated data-table pages from research/outputs/:
  - docs/study/*.md          (Pillars 1–4 audits & harmonization scorecard)
  - docs/treebanks/README.md (UD v2.19 treebank dimensions & catalog)
  - docs/comparisons/README.md (Single unified UD v2.19 extracted statistics table)

All manually edited files (docs/README.md, docs/_sidebar.md, docs/meetings/,
docs/comparison.md, docs/research.md, docs/languages/, docs/grew/, docs/comparisons/)
are NEVER overwritten unless explicitly requested with opt-in flags:
  --sync-ud-docs   Regenerate docs/languages/, docs/comparisons/, docs/grew/ from source
  --sync-meetings  Copy meetings/*.md into docs/meetings/
  --reset-home     Regenerate docs/README.md and docs/_sidebar.md

Preview locally (zero Node/npm required):
  python3 -m http.server -d docs 8000
"""

import csv
import html as html_lib
import json
import os
import posixpath
import re
import shutil
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(ROOT, "docs")
ROMANCE_SRC = os.path.join(ROOT, "romance-docs")
RESEARCH_OUT = os.path.join(ROOT, "data")

LANGUAGES = [
    ("ca", "Catalan", "Català", "Tier 1: Core Modern"),
    ("es", "Spanish", "Español", "Tier 1: Core Modern"),
    ("fr", "French", "Français", "Tier 1: Core Modern"),
    ("gl", "Galician", "Galego", "Tier 1: Core Modern"),
    ("it", "Italian", "Italiano", "Tier 1: Core Modern"),
    ("pt", "Portuguese", "Português", "Tier 1: Core Modern"),
    ("ro", "Romanian", "Română", "Tier 1: Core Modern"),
    ("lij", "Ligurian", "Lìgure", "Tier 2: Regional Modern"),
    ("nap", "Neapolitan", "Napulitano", "Tier 2: Regional Modern"),
    ("oc", "Occitan", "Occitan", "Tier 2: Regional Modern"),
    ("sc", "Sardinian", "Sardu", "Tier 2: Regional Modern"),
    ("scn", "Sicilian", "Sicilianu", "Tier 2: Regional Modern"),
    ("frm", "Middle French", "Moyen français", "Tier 3: Historical"),
    ("fro", "Old French", "Ancien français", "Tier 3: Historical"),
    ("pro", "Old Occitan", "Ancian occitan", "Tier 3: Historical"),
]
LANG_MAP = {c: (name, native, tier) for c, name, native, tier in LANGUAGES}

FLAG_MAP = {
    "FR.svg": "🇫🇷",
    "ES.svg": "🇪🇸",
    "IT.svg": "🇮🇹",
    "PT.svg": "🇵🇹",
    "RO.svg": "🇷🇴",
    "AR.svg": "🇦🇷",
    "BR.svg": "🇧🇷",
    "CL.svg": "🇨🇱",
    "CO.svg": "🇨🇴",
    "MX.svg": "🇲🇽",
    "PE.svg": "🇵🇪",
    "ES-CT.svg": '<span class="ud-flag-badge">CT</span>',
    "ES-GA.svg": '<span class="ud-flag-badge">GA</span>',
    "FR-OCC.svg": '<span class="ud-flag-badge">OCC</span>',
    "FR-ROYAL.svg": '<span class="ud-flag-badge">HIST</span>',
    "IT-CAM.svg": '<span class="ud-flag-badge">NAP</span>',
    "IT-LIG.svg": '<span class="ud-flag-badge">LIG</span>',
    "IT-SIC.svg": '<span class="ud-flag-badge">SCN</span>',
    "IT-SRD.svg": '<span class="ud-flag-badge">SC</span>',
}

UNIVERSAL_POS = {
    "ADJ", "ADP", "ADV", "AUX", "CCONJ", "DET", "INTJ", "NOUN", "NUM",
    "PART", "PRON", "PROPN", "PUNCT", "SCONJ", "SYM", "VERB", "X",
}

UNIVERSAL_DEPS = {
    "acl", "advcl", "advmod", "amod", "appos", "aux", "case", "cc", "ccomp",
    "clf", "compound", "conj", "cop", "csubj", "dep", "det", "discourse",
    "dislocated", "expl", "fixed", "flat", "goeswith", "iobj", "list", "mark",
    "nmod", "nsubj", "nummod", "obj", "obl", "orphan", "parataxis", "punct",
    "reparandum", "root", "vocative", "xcomp",
}

UNIVERSAL_FEATS = {
    "Abbr", "Animacy", "Aspect", "Case", "Clusivity", "Definite", "Degree",
    "Deixis", "DeixisRef", "Evident", "ExtPos", "Foreign", "Gender", "Mood",
    "NounClass", "Number", "NumType", "Person", "Polarity", "Polite", "Poss",
    "PronType", "Reflex", "Tense", "Typo", "VerbForm", "Voice",
}


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def clean_generated(reset_sidebar=False):
    for sub in ("languages", "grew", "comparisons", "study", "treebanks", "meetings"):
        p = os.path.join(DOCS_DIR, sub)
        if os.path.exists(p):
            shutil.rmtree(p)
    to_remove = ["README.md", "comparison.md", "research.md"]
    if reset_sidebar:
        to_remove.append("_sidebar.md")
    for fn in to_remove:
        p = os.path.join(DOCS_DIR, fn)
        if os.path.exists(p):
            os.remove(p)


def parse_frontmatter(raw):
    text = raw.replace("\r\n", "\n")
    m = re.match(r"^---\n([\s\S]*?)\n---\n?([\s\S]*)$", text)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        s = line.strip()
        if not s or s.startswith("#") or ":" not in s:
            continue
        k, v = s.split(":", 1)
        meta[k.strip()] = v.strip().strip("'\"")
    return meta, m.group(2)


def collect_inventory():
    inv = {}
    comp_dir = os.path.join(ROMANCE_SRC, "_treebank-comparisons")
    comp_langs = set()
    if os.path.isdir(comp_dir):
        for f in os.listdir(comp_dir):
            m = re.match(r"^([a-z]+)-comparison\.md$", f)
            if m:
                comp_langs.add(m.group(1))

    for code, name, native, tier in LANGUAGES:
        ldir = os.path.join(ROMANCE_SRC, code)
        entry = {
            "code": code,
            "name": name,
            "native": native,
            "tier": tier,
            "has_comp": code in comp_langs,
            "top": [],
            "pos": [],
            "feat": [],
            "dep": [],
            "pos_map": {},
            "feat_map": {},
            "dep_map": {},
            "routes": set(),
        }
        if os.path.isdir(ldir):
            for item in sorted(os.listdir(ldir)):
                full = os.path.join(ldir, item)
                if os.path.isfile(full) and item.endswith(".md"):
                    slug = item[:-3]
                    meta, _ = parse_frontmatter(open(full, encoding="utf8", errors="replace").read())
                    if slug in ("pos-index", "feat-index", "dep-index"):
                        entry["routes"].add(f"{slug.split('-')[0]}/")
                    else:
                        entry["top"].append({"slug": slug, "src": full, "title": meta.get("title") or slug})
                        entry["routes"].add("" if slug == "index" else slug)
                elif os.path.isdir(full) and item in ("pos", "feat", "dep"):
                    for sub in sorted(os.listdir(full)):
                        if not sub.endswith(".md"):
                            continue
                        slug = sub[:-3]
                        sfull = os.path.join(full, sub)
                        meta, _ = parse_frontmatter(open(sfull, encoding="utf8", errors="replace").read())
                        title = meta.get("title") or slug.rstrip("_").replace("-", ":")
                        rec = {"slug": slug, "src": sfull, "title": title, "shortdef": meta.get("shortdef", "")}
                        entry[item].append(rec)
                        entry[f"{item}_map"][title] = slug
                        entry[f"{item}_map"][slug] = slug
                        if ":" in title:
                            entry[f"{item}_map"][title.replace(":", "-")] = slug
                        entry["routes"].add(f"{item}/{slug}")
        inv[code] = entry
    return inv


def make_category_table(entry, cat):
    items = entry[cat]
    if not items:
        return f"_No individual {cat} pages are documented locally for {entry['name']}._"
    col = {"pos": "POS Tag", "feat": "Feature", "dep": "Relation"}[cat]
    lines = [f"| {col} | Description |", "|---|---|"]
    for it in items:
        desc = (it["shortdef"] or "").replace("|", "\\|")
        lines.append(f"| [`{it['title']}`](/languages/{entry['code']}/{cat}/{it['slug']}) | {desc} |")
    return "\n".join(lines)


def resolve_empty_link(label, entry):
    c = label.strip()
    code = entry["code"]
    if c in UNIVERSAL_POS:
        slug = entry["pos_map"].get(c) or (entry["pos_map"].get("AUX_") if c == "AUX" else None)
        if slug:
            return f"[`{c}`](/languages/{code}/pos/{slug})"
        return f"[`{c}`](https://universaldependencies.org/u/pos/{c}.html)"

    dep_slug = (
        entry["dep_map"].get(c)
        or entry["dep_map"].get(c.replace(":", "-"))
        or (entry["dep_map"].get("aux_") if c == "aux" else None)
    )
    if dep_slug:
        return f"[`{c}`](/languages/{code}/dep/{dep_slug})"
    base_dep = c.split(":")[0]
    if base_dep in UNIVERSAL_DEPS:
        bslug = entry["dep_map"].get(base_dep) or (entry["dep_map"].get("aux_") if base_dep == "aux" else None)
        if bslug:
            return f"[`{c}`](/languages/{code}/dep/{bslug})"
        return f"[`{c}`](https://universaldependencies.org/u/dep/{base_dep}.html)"

    feat_base = re.sub(r"\[[^\]]+\]", "", c.split("=")[0])
    fslug = entry["feat_map"].get(c) or entry["feat_map"].get(feat_base)
    if fslug:
        return f"[`{c}`](/languages/{code}/feat/{fslug})"
    if feat_base in UNIVERSAL_FEATS:
        return f"[`{c}`](https://universaldependencies.org/u/feat/{feat_base}.html)"
    return f"`{c}`"


def rewrite_url(url, lang_code, subdir, inv):
    if not url or re.match(r"^(https?:|mailto:|#)", url):
        return url
    raw_path, *rest = url.split("#", 1)
    anchor = f"#{rest[0]}" if rest else ""

    m_comp = re.search(r"treebanks/([a-z]+)-comparison\.html$", raw_path)
    if m_comp:
        return "/comparisons/"

    if raw_path.startswith(("../../u/", "../u/", "/u/")):
        cleaned = re.sub(r"^(\.\./)+", "", raw_path).lstrip("/")
        return f"https://universaldependencies.org/{cleaned}{anchor}"
    if "treebanks/" in raw_path:
        return f"https://universaldependencies.org/{raw_path[raw_path.index('treebanks/'):]}{anchor}"
    if raw_path.startswith("/"):
        return f"https://universaldependencies.org{raw_path}{anchor}"

    if raw_path.endswith(".html"):
        no_ext = raw_path[:-5]
        m_cross = re.match(r"^(?:\.\./)+([a-z]{2,3})/(.+)$", no_ext)
        if m_cross and m_cross.group(1) in inv:
            tl, rel = m_cross.group(1), m_cross.group(2)
            rel_fixed = re.sub(r"/AUX$", "/AUX_", re.sub(r"/aux$", "/aux_", rel))
            if rel_fixed == "index":
                return f"/languages/{tl}/{anchor}"
            if rel_fixed in inv[tl]["routes"]:
                return f"/languages/{tl}/{rel_fixed}{anchor}"
            return f"https://universaldependencies.org/{tl}/{rel}.html{anchor}"

        base = f"{subdir}/" if subdir else ""
        joined = posixpath.normpath(posixpath.join(base, no_ext))
        if joined.startswith(".."):
            return f"https://universaldependencies.org/{re.sub(r'^(\.\./)+', '', joined)}.html{anchor}"
        norm = {"pos/AUX": "pos/AUX_", "dep/aux": "dep/aux_"}.get(joined, joined)
        if norm == "index":
            return f"/languages/{lang_code}/{anchor}"
        if norm.endswith("/index"):
            cat = norm[:-6]
            if f"{cat}/" in inv[lang_code]["routes"] or inv[lang_code].get(cat):
                return f"/languages/{lang_code}/{cat}/{anchor}"
        if norm in inv[lang_code]["routes"]:
            return f"/languages/{lang_code}/{norm}{anchor}"
        return f"https://universaldependencies.org/{lang_code}/{joined}.html{anchor}"

    return url


def link_doc_citations(text, inv):
    def repl(m):
        code, rel = m.group(1), m.group(2)
        if code not in inv:
            return m.group(0)
        if rel == "index":
            return f"[`{code}/index.md`](/languages/{code}/)"
        if rel in inv[code]["routes"]:
            return f"[`{code}/{rel}.md`](/languages/{code}/{rel})"
        return m.group(0)
    return re.sub(r"`([a-z]{2,3})/([^`\s]+)\.md`", repl, text)


def transform_ud_markdown(body, lang_code, subdir, inv):
    entry = inv[lang_code]
    lines = body.split("\n")
    out = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in lines:
        if not in_fence:
            m_open = re.match(r"^(`{3,}|~{3,})[ \t]*([A-Za-z0-9_-]+)?[ \t]*$", line)
            if m_open:
                in_fence = True
                fence_char = m_open.group(1)[0]
                fence_len = len(m_open.group(1))
                lang_hint = (m_open.group(2) or "").lower()
                out.append(f"```{lang_hint}")
                continue

            m_inc = re.search(r"\{%\s*include\s+([a-z]+)-(pos|feat|dep)-table\.html\s*%\}", line)
            if m_inc:
                target = inv.get(m_inc.group(1), entry)
                out.append(make_category_table(target, m_inc.group(2)))
                continue
            if re.search(r"\{%[^%]+%\}", line):
                out.append(re.sub(r"\{%[^%]+%\}", "", line))
                continue

            p = re.sub(
                r'<span[^>]*class="flagspan"[^>]*>\s*<img[^>]*src="[^"]*flags/svg/([^"]+)"[^>]*\/?>\s*<\/span>',
                lambda m: FLAG_MAP.get(m.group(1), ""),
                line,
                flags=re.I,
            )
            p = re.sub(
                r'<img[^>]*src="[^"]*flags/svg/([^"]+)"[^>]*\/?>',
                lambda m: FLAG_MAP.get(m.group(1), ""),
                p,
                flags=re.I,
            )

            parts = re.split(r"(`[^`]*`)", p)
            for idx in range(0, len(parts), 2):
                seg = re.sub(r"\[([^\]]+)\]\(\)", lambda m: resolve_empty_link(m.group(1), entry), parts[idx])
                seg = re.sub(
                    r"\[([^\]]+)\]\(([^)\s]+)\)",
                    lambda m: f"[{m.group(1)}]({rewrite_url(m.group(2), lang_code, subdir, inv)})",
                    seg,
                )
                parts[idx] = seg
            out.append("".join(parts))
        else:
            if re.match(rf"^{re.escape(fence_char)}{{{fence_len},}}[ \t]*$", line):
                out.append("```")
                in_fence = False
            else:
                out.append(line)

    if in_fence:
        out.append("```")
    return "\n".join(out)


def build_languages(inv):
    for code, name, native, tier in LANGUAGES:
        e = inv[code]
        dest = os.path.join(DOCS_DIR, "languages", code)
        ensure_dir(dest)

        # Top pages (index.md -> README.md for Docsify + GitHub friendliness)
        for p in e["top"]:
            raw = open(p["src"], encoding="utf8", errors="replace").read()
            _, body = parse_frontmatter(raw)
            md = transform_ud_markdown(body, code, "", inv)
            if p["slug"] == "index":
                nav_links = []
                if e["pos"]:
                    nav_links.append(f"[POS Tags ({len(e['pos'])})](/languages/{code}/pos/)")
                if e["feat"]:
                    nav_links.append(f"[Features ({len(e['feat'])})](/languages/{code}/feat/)")
                if e["dep"]:
                    nav_links.append(f"[Dependencies ({len(e['dep'])})](/languages/{code}/dep/)")
                if e["has_comp"]:
                    nav_links.append("[Treebank Statistics](/comparisons/)")
                if nav_links:
                    md = f"> **Quick links ({name})**: " + " · ".join(nav_links) + "\n\n" + md
                out_name = "README.md"
            else:
                out_name = f"{p['slug']}.md"
            open(os.path.join(dest, out_name), "w", encoding="utf8").write(md.strip() + "\n")

        # Categories: pos, feat, dep
        for cat, cat_label in (("pos", "POS Tags"), ("feat", "Morphological Features"), ("dep", "Dependency Relations")):
            src_idx = os.path.join(ROMANCE_SRC, code, f"{cat}-index.md")
            items = e[cat]
            if not os.path.exists(src_idx) and not items:
                continue
            cat_dest = os.path.join(dest, cat)
            ensure_dir(cat_dest)

            if os.path.exists(src_idx):
                _, body = parse_frontmatter(open(src_idx, encoding="utf8", errors="replace").read())
                idx_md = transform_ud_markdown(body, code, cat, inv)
            else:
                idx_md = f"# {cat_label} — {name} (`{code}`)\n\n{make_category_table(e, cat)}"
            open(os.path.join(cat_dest, "README.md"), "w", encoding="utf8").write(idx_md.strip() + "\n")

            for it in items:
                _, body = parse_frontmatter(open(it["src"], encoding="utf8", errors="replace").read())
                md = transform_ud_markdown(body, code, cat, inv)
                if not re.search(r"^\s*#\s+", md, re.M):
                    hdr = f"# `{it['title']}`" + (f" — {it['shortdef']}" if it["shortdef"] else "")
                    md = f"{hdr}\n\n*{name} (`{code}`) · {cat_label}*\n\n" + md
                open(os.path.join(cat_dest, f"{it['slug']}.md"), "w", encoding="utf8").write(md.strip() + "\n")

        # Scoped per-language Docsify _sidebar.md
        sb = [
            "- [← Back to Home](/)",
            "- [All Languages](/languages/)",
            f"- **{name} (`{code}`)**",
            f"  - [Overview](/languages/{code}/)",
        ]
        for p in e["top"]:
            if p["slug"] != "index":
                sb.append(f"  - [{p['title']}](/languages/{code}/{p['slug']})")
        if e["has_comp"]:
            sb.append("  - [Treebank Statistics](/comparisons/)")
        for cat, lbl in (("pos", "POS Tags"), ("feat", "Features"), ("dep", "Dependencies")):
            if e[cat] or os.path.exists(os.path.join(ROMANCE_SRC, code, f"{cat}-index.md")):
                sb.append(f"- **{lbl} ({len(e[cat])})**")
                sb.append(f"  - [{lbl} Index](/languages/{code}/{cat}/)")
                for it in e[cat]:
                    sb.append(f"  - [`{it['title']}`](/languages/{code}/{cat}/{it['slug']})")
        sb_text = "\n".join(sb) + "\n"
        open(os.path.join(dest, "_sidebar.md"), "w", encoding="utf8").write(sb_text)
        # Also copy scoped sidebar into subdirs so Docsify uses it on /languages/fr/dep/...
        for cat in ("pos", "feat", "dep"):
            cdir = os.path.join(dest, cat)
            if os.path.isdir(cdir):
                open(os.path.join(cdir, "_sidebar.md"), "w", encoding="utf8").write(sb_text)

    # Languages directory README
    rows = [
        "# UD Romance Language Documentation",
        "",
        "Local documentation pages synced from `UniversalDependencies/docs` (`pages-source`, UD v2.19) across all Romance varieties.",
        "",
        "| Language | Code | Tier | POS | Features | Relations | Treebank Stats |",
        "|---|---|---|---:|---:|---:|---|",
    ]
    for code, name, native, tier in LANGUAGES:
        e = inv[code]
        pos_c = f"[{len(e['pos'])}](/languages/{code}/pos/)" if e["pos"] else "—"
        feat_c = f"[{len(e['feat'])}](/languages/{code}/feat/)" if e["feat"] else "—"
        dep_c = f"[{len(e['dep'])}](/languages/{code}/dep/)" if e["dep"] else "—"
        comp_c = "[Stats](/comparisons/)" if e["has_comp"] else "—"
        rows.append(f"| [**{name}**](/languages/{code}/) ({native}) | `{code}` | {tier} | {pos_c} | {feat_c} | {dep_c} | {comp_c} |")
    open(os.path.join(DOCS_DIR, "languages", "README.md"), "w", encoding="utf8").write("\n".join(rows) + "\n")


def build_study_and_catalog(inv):
    """Update ONLY the generated catalog page (docs/treebanks/README.md); Harmonization Study removed."""
    tb_dir = os.path.join(DOCS_DIR, "treebanks")
    ensure_dir(tb_dir)

    mapping = [
        ("06_treebank_catalog_v219.md", os.path.join(tb_dir, "README.md")),
    ]
    updated = []
    for src_name, dst in mapping:
        src = os.path.join(RESEARCH_OUT, src_name)
        if not os.path.exists(src):
            continue
        txt = open(src, encoding="utf8").read()
        txt = link_doc_citations(txt, inv)
        open(dst, "w", encoding="utf8").write(txt)
        updated.append(os.path.relpath(dst, ROOT))
    return updated


def build_grew():
    dest = os.path.join(DOCS_DIR, "grew")
    ensure_dir(dest)
    files = sorted(f for f in os.listdir(GREW_SRC) if f.endswith(".grew"))
    meta = []

    for fn in files:
        slug = fn[:-5].replace("_", "-")
        raw = open(os.path.join(GREW_SRC, fn), encoding="utf8").read().replace("\r\n", "\n")
        intro, blocks, pending, seen = [], [], [], False
        for line in raw.splitlines():
            s = line.strip()
            if not s:
                if not seen and intro:
                    seen = True
                continue
            if s.startswith("//"):
                txt = re.sub(r"^//\s?", "", s)
                (pending if seen else intro).append(txt)
            else:
                seen = True
                blocks.append((pending, s))
                pending = []

        first = intro[0] if intro else slug
        nice = re.sub(r"^Phenomenon\s+\d+:\s*", "", first, flags=re.I)
        nice = re.sub(r"\s*--.*$", "", nice).strip()
        num = fn[:2]

        out = [f"# {num}. {nice}", ""]
        if intro:
            out.append("> " + "\n> ".join(intro))
            out.append("")
        for i, (comments, pat) in enumerate(blocks, 1):
            heading = " ".join(comments) if comments else f"Pattern {i}"
            url = "https://universal.grew.fr/?request=" + urllib.parse.quote(pat)
            out += [
                f"### {i}. {heading}",
                "",
                "```text",
                pat,
                "```",
                "",
                f'<a class="grew-btn" href="{url}" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>',
                "",
            ]
        if pending:
            out += ["> " + " ".join(pending), ""]
        out += ["## Raw `.grew` File", "", "```text", raw.strip(), "```", ""]
        open(os.path.join(dest, f"{slug}.md"), "w", encoding="utf8").write("\n".join(out))
        meta.append((fn, slug, f"{num}. {nice}"))

    readme = open(os.path.join(GREW_SRC, "README.md"), encoding="utf8").read()
    for fn, slug, _ in meta:
        readme = readme.replace(f"`{fn}`", f"[`{fn}`](/grew/{slug})")
    readme = readme.replace("../guideline_comparison_tables.md", "/comparison")
    open(os.path.join(dest, "README.md"), "w", encoding="utf8").write(readme)
    return meta


STATS_CSV = os.path.join(ROOT, "data", "treebank_statistics.csv")


def _fmt_pct(count, total):
    if not count or not total:
        return "0%"
    pct = 100 * count / total
    if pct < 0.01:
        return (f"{pct:.4f}".rstrip("0").rstrip(".") + "%") if pct >= 0.0001 else "0.0001%"
    return f"{pct:.2f}%"


def _extract_feature_rows_from_json(tbs):
    """Return ordered list of (feature_name, {tb_col: formatted_value}) from treebanks_stats.json."""
    specs = [
        ("Sentences", lambda t: f"{t['sentences']:,}"),
        ("Tokens", lambda t: f"{t['tokens']:,}"),
        ("Words", lambda t: f"{t['words']:,}"),
        ("Avg sent length", lambda t: f"{t['words'] / max(t['sentences'], 1):.1f}"),
        ("Mean dep distance (MDD)", lambda t: f"{t['dep_dist_sum'] / max(t['dep_dist_count'], 1):.2f}"),
        ("MWT %", lambda t: f"{100 * t['mwts'] / max(t['words'], 1):.1f}%"),
        ("Lemmas %", lambda t: f"{100 * t['has_lemma'] / max(t['words'], 1):.0f}%"),
        ("XPOS %", lambda t: f"{100 * t['has_xpos'] / max(t['words'], 1):.0f}%"),
        ("Enhanced deps %", lambda t: f"{100 * t['has_deps'] / max(t['words'], 1):.0f}%"),
        ("UPOS tags (of 17)", lambda t: str(len(t["upos"]))),
        ("Feature keys", lambda t: str(len(t["feat_keys"]))),
        ("Layered features", lambda t: str(len(t["layered_feats"]))),
        ("Deprels (total)", lambda t: str(len(t["deprel"]))),
        ("Deprel subtypes", lambda t: str(sum(1 for r in t["deprel"] if ":" in r))),
        ("AUX lemmas", lambda t: str(len(t["aux_lemmas"]))),
    ]

    # All 17 Universal POS tags (% of syntactic words)
    all_upos = [
        "ADJ", "ADP", "ADV", "AUX", "CCONJ", "DET", "INTJ", "NOUN",
        "NUM", "PART", "PRON", "PROPN", "PUNCT", "SCONJ", "SYM", "VERB", "X",
    ]
    for tag in all_upos:
        specs.append((
            f"UPOS: {tag} %",
            lambda t, u=tag: _fmt_pct(t["upos"].get(u, 0), t["words"]),
        ))

    # All Universal base dependency labels attested across the 51 treebanks (base + :subtypes combined = 100%)
    all_base_rels = sorted({r.split(":")[0] for t in tbs for r in t["deprel"]})
    for rel in all_base_rels:
        specs.append((
            f"Deprel: {rel} %",
            lambda t, b=rel: _fmt_pct(
                sum(cnt for k, cnt in t["deprel"].items() if k == b or k.startswith(b + ":")),
                t["words"],
            ),
        ))

    # All dependency subtypes attested across the 51 Romance treebanks (% of syntactic words)
    all_subtypes = sorted({r for t in tbs for r in t["deprel"] if ":" in r})
    for sub in all_subtypes:
        specs.append((
            f"Subtype: {sub} %",
            lambda t, s=sub: _fmt_pct(t["deprel"].get(s, 0), t["words"]),
        ))

    out = {}
    order = []
    for feat_name, fn in specs:
        order.append(feat_name)
        out[feat_name] = {f"{t['code']}-{t['treebank']}": fn(t) for t in tbs}
    return order, out


def sync_statistics_csv():
    """
    Create or refresh transposed docs/comparisons/treebank_statistics.csv:
      - Rows    = features/metrics to compare (easy to add or delete a row!)
      - Columns = feature, notes, <code-Treebank for all 51 treebanks>

    When refreshing an existing CSV:
      - Preserves row order, any custom rows added by the team, any rows deleted
        by the team, and every value in the `notes` column!
    """
    stats_path = os.path.join(RESEARCH_OUT, "treebanks_stats.json")
    if not os.path.exists(stats_path):
        return False

    ensure_dir(os.path.dirname(STATS_CSV))
    tbs = json.load(open(stats_path, encoding="utf8"))
    tb_cols = [f"{t['code']}-{t['treebank']}" for t in tbs]
    default_order, computed = _extract_feature_rows_from_json(tbs)
    fieldnames = ["feature", "notes"] + tb_cols

    # Check if an existing transposed CSV already exists (has 'feature' column)
    existing_rows = None
    if os.path.exists(STATS_CSV):
        with open(STATS_CSV, encoding="utf8", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames and "feature" in reader.fieldnames:
                existing_rows = list(reader)

    rows_to_write = []
    if existing_rows is not None:
        # Preserve exact rows & notes from the team's CSV; refresh numbers for known features
        for r in existing_rows:
            feat = r.get("feature", "").strip()
            if not feat:
                continue
            new_row = {"feature": feat, "notes": r.get("notes", "")}
            if feat in computed:
                for col in tb_cols:
                    new_row[col] = computed[feat].get(col, r.get(col, ""))
            else:
                for col in tb_cols:
                    new_row[col] = r.get(col, "")
            rows_to_write.append(new_row)
    else:
        for feat in default_order:
            new_row = {"feature": feat, "notes": ""}
            for col in tb_cols:
                new_row[col] = computed[feat].get(col, "")
            rows_to_write.append(new_row)

    with open(STATS_CSV, "w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows_to_write)
    return True


def _classify_genre(col, code, raw_genre):
    """Return a short (label, css_class) modality/genre badge for a treebank header."""
    g = (raw_genre or "").lower()
    if code in ("fro", "frm", "pro") or col == "it-Old":
        return ("hist", "genre-hist")
    if col in ("fr-ParisStories", "fr-Rhapsodie", "it-KIParlaForest", "es-COSER", "fr-PoitevinDIVITAL") or (
        "spoken" in g and "news" not in g and "wiki" not in g
    ):
        return ("spoken", "genre-spoken")
    if col in ("it-PoSTWITA", "it-TWITTIRO", "pt-DANTEStocks") or (
        "social" in g and "news" not in g and "wiki" not in g
    ):
        return ("social", "genre-social")
    if col == "it-Valico" or "learner" in g:
        return ("learner", "genre-learner")
    if col == "ro-SiMoNERo" or ("medical" in g and "news" not in g):
        return ("bio", "genre-bio")
    if col in ("it-ParlaMint", "pt-PortJur"):
        return ("legal/parl", "")
    if col == "pt-PetroGold":
        return ("tech", "")
    if col == "fr-FQB":
        return ("qa", "")
    parts = [p.strip() for p in re.split(r"[,;\s]+", g) if p.strip()]
    if len(parts) == 1:
        p = parts[0]
        if p == "nonfiction":
            return ("nonfict", "")
        return (p[:8], "")
    if "fiction" in parts and len(parts) <= 2 and "news" not in parts:
        return ("fiction", "")
    if "news" in parts and "wiki" in parts and len(parts) == 2:
        return ("news/wiki", "")
    if "news" in parts and len(parts) == 1:
        return ("news", "")
    return ("mixed", "")


def _parse_numeric(val_str):
    s = (val_str or "").strip()
    if not s:
        return None, False
    is_pct = s.endswith("%")
    num_s = s[:-1] if is_pct else s
    num_s = num_s.replace(",", "")
    try:
        return float(num_s), is_pct
    except ValueError:
        return None, False


def _percentile(sorted_vals, p):
    if not sorted_vals:
        return 0.0
    k = (len(sorted_vals) - 1) * p
    f = int(k)
    c = min(f + 1, len(sorted_vals) - 1)
    if f == c:
        return sorted_vals[f]
    return sorted_vals[f] + (k - f) * (sorted_vals[c] - sorted_vals[f])


def _fmt_stat_val(val, is_pct, feat_name):
    if is_pct:
        if val == 0:
            return "0%"
        if feat_name in ("Lemmas %", "XPOS %", "Enhanced deps %"):
            return f"{val:.0f}%"
        if feat_name == "MWT %":
            return f"{val:.1f}%"
        return f"{val:.2f}%"
    if feat_name in ("Sentences", "Tokens", "Words"):
        return f"{int(round(val)):,}"
    if feat_name in ("Avg sent length",):
        return f"{val:.1f}"
    if feat_name in ("Mean dep distance (MDD)",):
        return f"{val:.2f}"
    return f"{int(round(val))}"


def _analyze_row_outliers(row, col_meta, feat_name, highlight=True):
    """Return (median_str, summary_html, cell_class_map) for a table row."""
    parsed = []
    is_pct = False
    for col, _, _, _ in col_meta:
        v, p = _parse_numeric(row.get(col, ""))
        if v is not None:
            parsed.append((col, v))
            is_pct = is_pct or p
    if not parsed:
        return "—", "—", {}

    vals = sorted(v for _, v in parsed)
    med = _percentile(vals, 0.5)
    q1 = _percentile(vals, 0.25)
    q3 = _percentile(vals, 0.75)
    iqr = q3 - q1
    vmin, vmax = vals[0], vals[-1]

    med_str = _fmt_stat_val(med, is_pct, feat_name)
    rng_str = f"{_fmt_stat_val(vmin, is_pct, feat_name)}–{_fmt_stat_val(vmax, is_pct, feat_name)}"

    classes = {}
    highs = []
    if highlight and vmax > vmin:
        # Robust Tukey fence with minimum floor so tiny 0.01% noise doesn't trigger
        min_delta = 0.25 if is_pct else max(0.5, 0.15 * max(med, 1.0))
        hi_thresh = max(q3 + 1.5 * iqr, med + min_delta)
        lo_thresh = min(q1 - 1.5 * iqr, med - min_delta)
        for col, v in parsed:
            if v > hi_thresh and v > 0:
                classes[col] = "val-high"
                highs.append((v, col))
            elif v < lo_thresh and med > min_delta:
                classes[col] = "val-low"

    highs.sort(reverse=True)
    esc = html_lib.escape
    nonzero = sum(1 for _, v in parsed if v > 0)
    prefix = f"{nonzero}/{len(parsed)} TBs · " if feat_name.startswith("Subtype: ") else ""
    if highs:
        top_names = ", ".join(f"<code>{esc(c)}</code>" for _, c in highs[:3])
        extra = f" (+{len(highs) - 3})" if len(highs) > 3 else ""
        summary_html = f"{esc(prefix + rng_str)}<br>↑ {top_names}{extra}"
    else:
        summary_html = esc(prefix + rng_str)
    return med_str, summary_html, classes


def build_comparisons(inv=None, refresh_stats=False):
    """
    Render docs/comparisons/README.md directly from transposed
    data/treebank_statistics.csv with:
      1. Compact 14-language median summaries (UPOS % & Base Deprels %)
      2. 4 focused 51-treebank tables (Overview, UPOS %, Base Deprels %, Subtypes %)
      3. Median + Range/Outliers summary columns & subtle IQR outlier highlighting
      4. Compact genre/modality pills under each treebank header
    """
    dest = os.path.join(DOCS_DIR, "comparisons")
    ensure_dir(dest)

    for fn in os.listdir(dest):
        if fn.endswith(".md") and fn != "README.md":
            os.remove(os.path.join(dest, fn))

    needs_sync = refresh_stats or not os.path.exists(STATS_CSV)
    if not needs_sync:
        with open(STATS_CSV, encoding="utf8", newline="") as f:
            hdr = next(csv.reader(f), [])
            if "feature" not in hdr:
                needs_sync = True
    if needs_sync:
        sync_statistics_csv()

    if not os.path.exists(STATS_CSV):
        open(os.path.join(dest, "README.md"), "w", encoding="utf8").write(
            "# Treebank Statistics (UD v2.19)\n\n_Run `python3 scripts/run_all.py` to generate `treebank_statistics.csv`._\n"
        )
        return []

    url_map = {}
    genre_map = {}
    lang_name_map = {c: name for c, name, _, _ in LANGUAGES}
    stats_path = os.path.join(RESEARCH_OUT, "treebanks_stats.json")
    if os.path.exists(stats_path):
        for t in json.load(open(stats_path, encoding="utf8")):
            k = f"{t['code']}-{t['treebank']}"
            url_map[k] = t.get("url", "")
            genre_map[k] = t.get("readme", {}).get("genre", "")
            lang_name_map[t["code"]] = t.get("language", t["code"])

    with open(STATS_CSV, encoding="utf8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        rows = list(reader)

    tb_cols = [c for c in fieldnames if c not in ("feature", "notes")]

    lang_groups = []
    col_meta = []
    cols_by_lang = {}
    prev_code = None
    for col in tb_cols:
        code, tb_short = col.split("-", 1) if "-" in col else (col, col)
        is_sep = prev_code is not None and code != prev_code
        g_label, g_cls = _classify_genre(col, code, genre_map.get(col, ""))
        col_meta.append((col, code, tb_short, is_sep, g_label, g_cls))
        cols_by_lang.setdefault(code, []).append(col)
        if lang_groups and lang_groups[-1][0] == code:
            lang_groups[-1][2] += 1
        else:
            lang_groups.append([code, lang_name_map.get(code, code), 1, is_sep])
        prev_code = code

    # Split rows into 4 focused groups while preserving CSV order & custom rows
    overview_rows, upos_rows, deprel_rows, subtype_rows = [], [], [], []
    for r in rows:
        feat = (r.get("feature") or "").strip()
        if not feat:
            continue
        if feat.startswith("UPOS: "):
            upos_rows.append(r)
        elif feat.startswith("Deprel: "):
            deprel_rows.append(r)
        elif feat.startswith("Subtype: "):
            subtype_rows.append(r)
        else:
            overview_rows.append(r)

    esc = html_lib.escape

    def render_51tb_table(section_rows, strip_prefix="", highlight_outliers=True):
        parts = [
            '<div class="ud-stats-wrap">',
            '<table class="ud-stats-table">',
            "<thead>",
            '<tr class="lang-row">',
            '<th class="col-feat" rowspan="2">Feature</th>',
            '<th class="col-notes" rowspan="2">Notes</th>',
            '<th class="col-med" rowspan="2">Median</th>',
            '<th class="col-out" rowspan="2">Range &amp; High Outliers</th>',
        ]
        for code, lname, span, is_sep in lang_groups:
            sep_cls = " lang-sep" if is_sep else ""
            parts.append(
                f'<th colspan="{span}" class="lang-{esc(code)}{sep_cls}">{esc(lname)} (<code>{esc(code)}</code>)</th>'
            )
        parts.append("</tr>")

        parts.append('<tr class="tb-row">')
        for col, code, tb_short, is_sep, g_label, g_cls in col_meta:
            sep_cls = " lang-sep" if is_sep else ""
            url = url_map.get(col)
            name_html = (
                f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(tb_short)}</a>'
                if url
                else esc(tb_short)
            )
            pill = f'<br><span class="genre-pill {g_cls}">{esc(g_label)}</span>' if g_label else ""
            parts.append(f'<th class="lang-{esc(code)}{sep_cls}">{name_html}{pill}</th>')
        parts.append("</tr></thead><tbody>")

        simple_meta = [(c, cd, ts, sep) for c, cd, ts, sep, _, _ in col_meta]
        for r in section_rows:
            feat = r.get("feature", "").strip()
            disp = feat[len(strip_prefix):] if strip_prefix and feat.startswith(strip_prefix) else feat
            notes = r.get("notes", "").strip()
            med_str, summary_html, cell_cls = _analyze_row_outliers(
                r, simple_meta, feat, highlight=highlight_outliers
            )
            parts.append("<tr>")
            parts.append(f'<td class="col-feat">{esc(disp)}</td>')
            parts.append(f'<td class="col-notes">{esc(notes)}</td>')
            parts.append(f'<td class="col-med">{esc(med_str)}</td>')
            parts.append(f'<td class="col-out">{summary_html}</td>')
            for col, code, _, is_sep, _, _ in col_meta:
                sep_cls = " lang-sep" if is_sep else ""
                hi_cls = f" {cell_cls[col]}" if col in cell_cls else ""
                val = r.get(col, "")
                parts.append(f'<td class="lang-{esc(code)}{sep_cls}{hi_cls}">{esc(val)}</td>')
            parts.append("</tr>")

        parts.append("</tbody></table></div>")
        return "\n".join(parts)

    def render_14lang_table(section_rows, strip_prefix=""):
        lang_order = [c for c, _, _, _ in lang_groups]
        lang_meta_cols = [(c, c, c, idx > 0) for idx, c in enumerate(lang_order)]
        parts = [
            '<div class="ud-stats-wrap">',
            '<table class="ud-stats-table">',
            "<thead>",
            '<tr class="lang-row">',
            '<th class="col-feat">Feature</th>',
            '<th class="col-med">Median</th>',
        ]
        for code in lang_order:
            n_tb = len(cols_by_lang[code])
            lname = lang_name_map.get(code, code)
            parts.append(
                f'<th class="lang-{esc(code)}" title="{esc(lname)} ({n_tb} TB)"><code>{esc(code)}</code><br><span class="genre-pill">{n_tb} TB{"s" if n_tb > 1 else ""}</span></th>'
            )
        parts.append("</tr></thead><tbody>")

        for r in section_rows:
            feat = r.get("feature", "").strip()
            disp = feat[len(strip_prefix):] if strip_prefix and feat.startswith(strip_prefix) else feat
            lang_row = {}
            for code in lang_order:
                lvals = []
                is_pct = False
                for col in cols_by_lang[code]:
                    v, p = _parse_numeric(r.get(col, ""))
                    if v is not None:
                        lvals.append(v)
                        is_pct = is_pct or p
                if lvals:
                    lvals.sort()
                    lang_row[code] = _fmt_stat_val(_percentile(lvals, 0.5), is_pct, feat)
                else:
                    lang_row[code] = "—"

            med_str, _, cell_cls = _analyze_row_outliers(lang_row, lang_meta_cols, feat, highlight=True)
            parts.append("<tr>")
            parts.append(f'<td class="col-feat">{esc(disp)}</td>')
            parts.append(f'<td class="col-med">{esc(med_str)}</td>')
            for code in lang_order:
                hi_cls = f" {cell_cls[code]}" if code in cell_cls else ""
                parts.append(f'<td class="lang-{esc(code)}{hi_cls}">{esc(lang_row[code])}</td>')
            parts.append("</tr>")

        parts.append("</tbody></table></div>")
        return "\n".join(parts)

    gh_blob = "https://github.com/ellepannitto/romance-annotation/blob/main"
    md_parts = [
        "# Treebank Statistics (UD v2.19)",
        "",
        f"Editable source CSV on GitHub: [`data/treebank_statistics.csv`]({gh_blob}/data/treebank_statistics.csv) "
        "— **rows = features** (add or remove rows directly in the CSV and record team decisions in `notes` using `@NoteYourName: ...`), "
        "**columns = treebanks** color-coded by language with modality/genre tags (`spoken`, `hist`, `social`, `learner`, `bio`, `news`, `mixed`). "
        "After editing the CSV, run `python3 scripts/build_docs.py`.",
        "",
        "> **Reading the highlights:** Cells shaded in **amber** (`↑`) sit significantly above the cross-Romance interquartile range (Tukey upper fence); cells in *cool blue* sit significantly below. Use the genre tag under each treebank name to distinguish genre effects (e.g., `spoken` / `hist` / `social`) from annotation divergences.",
        "",
        "## 1. Cross-Language Summary (14 Varieties — Median Across Treebanks)",
        "",
        "### 1.1 UPOS Distribution by Language (%)",
        "",
        render_14lang_table(upos_rows, strip_prefix="UPOS: "),
        "",
        '<details class="ud-texts-box">',
        f"<summary><strong>1.2 Base Dependency Relations by Language (% — {len(deprel_rows)} relations, click to expand)</strong></summary>",
        "",
        render_14lang_table(deprel_rows, strip_prefix="Deprel: "),
        "",
        "</details>",
        "",
        '<details class="ud-texts-box">',
        f"<summary><strong>1.3 All Dependency Subtypes by Language (% — {len(subtype_rows)} subtypes, click to expand)</strong></summary>",
        "",
        render_14lang_table(subtype_rows, strip_prefix="Subtype: "),
        "",
        "</details>",
        "",
        "## 2. Overview & Structural Metrics (All 51 Treebanks)",
        "",
        render_51tb_table(overview_rows, highlight_outliers=False),
        "",
        "## 3. UPOS Distribution (%) — All 51 Treebanks",
        "",
        render_51tb_table(upos_rows, strip_prefix="UPOS: ", highlight_outliers=True),
        "",
        "## 4. Universal Dependency Relations (%) — All 51 Treebanks",
        "",
        f"Each row aggregates the base relation plus all its language-specific `:subtypes` (so all {len(deprel_rows)} rows sum to 100% per treebank).",
        "",
        render_51tb_table(deprel_rows, strip_prefix="Deprel: ", highlight_outliers=True),
        "",
        f"## 5. All Dependency Subtypes Used in Romance Treebanks (%) — {len(subtype_rows)} Subtypes",
        "",
        "Every `:subtype` attested across the 51 curated UD v2.19 Romance treebanks, with treebank adoption counts (`N/51 TBs`) and high-usage highlights.",
        "",
        render_51tb_table(subtype_rows, strip_prefix="Subtype: ", highlight_outliers=True),
        "",
    ]

    open(os.path.join(dest, "README.md"), "w", encoding="utf8").write("\n".join(md_parts))
    return [("all", "Unified Statistics")]


def build_meetings():
    dest = os.path.join(DOCS_DIR, "meetings")
    ensure_dir(dest)
    files = sorted([f for f in os.listdir(MEETINGS_SRC) if f.endswith(".md")], reverse=True) if os.path.isdir(MEETINGS_SRC) else []
    items = []
    rows = ["# Meeting Notes", "", "| Date | Notes |", "|---|---|"]
    for fn in files:
        slug = fn[:-3]
        raw = open(os.path.join(MEETINGS_SRC, fn), encoding="utf8").read()
        m = re.search(r"^#\s+(.+)$", raw, re.M)
        title = m.group(1).strip() if m else slug
        open(os.path.join(dest, fn), "w", encoding="utf8").write(raw)
        items.append((slug, title))
        rows.append(f"| `{slug}` | [{title}](/meetings/{slug}) |")
    open(os.path.join(dest, "README.md"), "w", encoding="utf8").write("\n".join(rows) + "\n")
    return items


def build_home_and_sidebar(grew_meta, comp_items, meeting_items, reset_home=False):
    home = """# UD Romance Annotation Explorer

> **Work in progress:** This site and the accompanying Romance UD harmonization study are under active development. Tables, analyses, and draft guidelines are preliminary and subject to revision.

Systematic comparison of **Universal Dependencies** annotation guidelines and the **51 curated Romance treebanks (UD v2.19)** from `treebank-list.tsv`, anchored in *The Oxford Guide to the Romance Languages* (Ledgeway & Maiden, 2016).

## Main Sections

| Section | Description |
|---|---|
| **[Harmonization Study (4 Pillars)](/study/)** | Executive synthesis, 21-desiderata scorecard, Doc-vs-Doc audit, 21 treebank compliance tests, intra-language Jaccard scores, and *Oxford Guide* typology |
| **[Treebanks Catalog (UD v2.19)](/treebanks/)** | Official descriptions, genres, licenses, annotation provenance, v2.19 dimensions for all 51 treebanks, and laptop clone instructions |
| **[Guideline Comparison Tables](/comparison)** | Primary-source cross-language comparison across 9 key grammatical phenomena |
| **[Language Documentation (14 Varieties)](/languages/)** | Complete local UD docs with resolved links and generated POS / Feature / Relation tables |
| **[Grew-match Queries](/grew/)** | Phase 2 verification patterns with one-click links to `universal.grew.fr` |
| **[Treebank Statistics Comparisons](/comparisons/)** | Side-by-side statistics tables for 8 multi-treebank Romance languages |
| **[Meeting Notes](/meetings/)** | Team meeting minutes, checklist of constructions, and deliverables |

## Quick Local Usage (Zero Build Step)

```bash
# 1. Clone all 51 UD v2.19 treebanks locally (gitignored, not pushed to GitHub)
./scripts/clone-treebanks.sh

# 2. Re-run all Python audits and refresh generated data tables in docs/
python3 scripts/run_all.py

# 3. Preview this website locally (pure Python, no Node.js needed)
python3 -m http.server -d docs 8000
```
"""
    readme_path = os.path.join(DOCS_DIR, "README.md")
    if reset_home or not os.path.exists(readme_path):
        open(readme_path, "w", encoding="utf8").write(home)

    sb = [
        "- **Home**",
        "  - [Overview](/)",
        "- **Harmonization Study**",
        "  - [Synthesis & Scorecard](/study/)",
        "  - [Pillar 1: Doc-vs-Doc Audit](/study/doc-audit)",
        "  - [Pillar 2: Doc vs. Treebanks](/study/compliance)",
        "  - [Pillar 3: Structural Differences](/study/structural)",
        "  - [Pillar 4: Oxford Guide Typology](/study/typology)",
        "  - [Treebanks Catalog (v2.19)](/treebanks/)",
        "- **Guideline Overviews**",
        "  - [Comparison Tables](/comparison)",
        "  - [Research Notes (UD v2.18)](/research)",
        "  - [All Languages](/languages/)",
        "- **Grew-match Queries**",
        "  - [Overview & Usage](/grew/)",
    ]
    for _, slug, title in grew_meta:
        sb.append(f"  - [{title}](/grew/{slug})")
    sb.append("- **Treebank Statistics**")
    sb.append("  - [All Comparisons](/comparisons/)")
    for code, name in comp_items:
        sb.append(f"  - [{name} (`{code}`)](/comparisons/{code})")
    sb.append("- **Meeting Notes**")
    sb.append("  - [All Meetings](/meetings/)")
    for slug, title in meeting_items:
        sb.append(f"  - [{title}](/meetings/{slug})")

    sidebar_path = os.path.join(DOCS_DIR, "_sidebar.md")
    if reset_home or not os.path.exists(sidebar_path):
        open(sidebar_path, "w", encoding="utf8").write("\n".join(sb) + "\n")


def main():
    args = set(sys.argv[1:])
    sync_ud = "--sync-ud-docs" in args
    refresh_stats = "--refresh-stats" in args

    ensure_dir(DOCS_DIR)
    inv = collect_inventory()

    # Always update generated data-table pages only (from data/)
    import subprocess
    tb_cmd = [sys.executable, os.path.join(ROOT, "scripts", "build_treebank_catalog.py")]
    if refresh_stats:
        tb_cmd.append("--refresh-stats")
    subprocess.run(tb_cmd, cwd=ROOT, check=False)

    build_comparisons(inv, refresh_stats=refresh_stats)
    print("Updated generated data-table pages: docs/treebanks/README.md, docs/comparisons/README.md")

    if sync_ud:
        p = os.path.join(DOCS_DIR, "languages")
        if os.path.exists(p):
            shutil.rmtree(p)
        build_languages(inv)
        print("Synced docs/languages/ (--sync-ud-docs).")

    print("Preserved manually edited files (docs/README.md, docs/_sidebar.md, docs/collaborators.md, docs/meetings/, docs/comparison.md, docs/oxford-romance/, etc.).")


if __name__ == "__main__":
    main()
