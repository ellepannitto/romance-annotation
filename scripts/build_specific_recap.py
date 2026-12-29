#!/usr/bin/env python3
"""
Builds a page-by-page comparative recap of all language-specific UD subpages
(`pos/*.md`, `feat/*.md`, `dep/*.md`) across the 14 curated Romance varieties:

  - docs/ud-structure/recap/README.md           (overview of POS / feat / dep recaps)
  - docs/ud-structure/recap/pos.md              (17 POS tags matrix, ✓ / -)
  - docs/ud-structure/recap/feat.md             (33 Features matrix, ✓ / -)
  - docs/ud-structure/recap/dep.md              (108 Relations & Subtypes matrix, ✓ / -)
  - docs/ud-structure/recap/<cat>/<slug>.md     (side-by-side comparison page per item,
                                                 e.g. dep/det-poss.md, feat/Clitic.md, pos/AUX_.md)
  - docs/ud-structure/recap/<cat>/texts/<slug>.md (editable MD source supporting @NoteAuthor: ...)

SAFETY:
  - NEVER touches docs/README.md or docs/_sidebar.md.
  - NEVER overwrites existing docs/ud-structure/recap/<cat>/texts/*.md
    (pass --reset-texts only if you explicitly want to recreate them).
"""

import html as html_lib
import json
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROMANCE_DOCS = os.path.join(ROOT, "romance-docs")
DOCS_DIR = os.path.join(ROOT, "docs")
RECAP_DIR = os.path.join(DOCS_DIR, "ud-structure", "recap")
UDEFS_PATH = os.path.join(ROOT, "data", "ud_universal_defs.json")

sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_docs as bd

CURATED_LANGS = [
    ("ca", "Catalan", "Tier 1"),
    ("es", "Spanish", "Tier 1"),
    ("fr", "French", "Tier 1"),
    ("gl", "Galician", "Tier 1"),
    ("it", "Italian", "Tier 1"),
    ("pt", "Portuguese", "Tier 1"),
    ("ro", "Romanian", "Tier 1"),
    ("lij", "Ligurian", "Tier 2"),
    ("oc", "Occitan", "Tier 2"),
    ("sc", "Sardinian", "Tier 2"),
    ("scn", "Sicilian", "Tier 2"),
    ("fro", "Old French", "Tier 3"),
    ("frm", "Middle French", "Tier 3"),
    ("pro", "Old Occitan", "Tier 3"),
]

LANG_CODES = [c for c, _, _ in CURATED_LANGS]
LANG_META = {c: (n, t) for c, n, t in CURATED_LANGS}
NOTE_RE = re.compile(r"^@Note([A-Za-z0-9_-]*):\s*(.+)$")


def format_inline_code(text):
    escaped = html_lib.escape((text or "").strip())
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)


GITHUB_BLOB = "https://github.com/ellepannitto/romance-annotation/blob/main"


def render_notes_in_markdown(md_text):
    out = []
    count = 0
    in_fence = False
    for line in md_text.splitlines():
        if re.match(r"^\s*```", line):
            in_fence = not in_fence
            out.append(line)
            continue
        if not in_fence:
            m = NOTE_RE.match(line.strip())
            if m:
                author = m.group(1)
                tag = f"@Note{author}" if author else "@Note"
                cls = f" note-{author.lower()}" if author else ""
                body = format_inline_code(m.group(2).strip())
                out.append(
                    f'<div class="ud-author-note{cls}"><span class="ud-note-tag">{html_lib.escape(tag)}</span> {body}</div>'
                )
                count += 1
                continue
        out.append(line)
    return "\n".join(out), count


def ud_general_url(cat, slug, display_title):
    if cat == "pos":
        tag = display_title.rstrip("_")
        return f"https://universaldependencies.org/u/pos/{tag}.html"
    if cat == "feat":
        base = display_title.split("[")[0].split("-")[0]
        if base in bd.UNIVERSAL_FEATS:
            return f"https://universaldependencies.org/u/feat/{base}.html"
        return "https://universaldependencies.org/u/feat/index.html"
    # dep
    base = display_title.split(":")[0].rstrip("_")
    if base in bd.UNIVERSAL_DEPS:
        return f"https://universaldependencies.org/u/dep/{base}.html"
    return "https://universaldependencies.org/u/dep/index.html"


def display_label(cat, slug, items_by_lang):
    # Pick frontmatter title if consistent, else derive from slug
    for c in LANG_CODES:
        if c in items_by_lang and items_by_lang[c]["title"]:
            return items_by_lang[c]["title"]
    if cat == "dep":
        return slug.rstrip("_").replace("-", ":")
    if cat == "pos":
        return slug.rstrip("_")
    return slug


def collect_specific_pages():
    """Return {cat: {slug: {lang_code: {title, shortdef, body, words, examples}}}}."""
    data = {"pos": defaultdict(dict), "feat": defaultdict(dict), "dep": defaultdict(dict)}
    for code, _, _ in CURATED_LANGS:
        for cat in ("pos", "feat", "dep"):
            cdir = os.path.join(ROMANCE_DOCS, code, cat)
            if not os.path.isdir(cdir):
                continue
            for fn in sorted(os.listdir(cdir)):
                if not fn.endswith(".md"):
                    continue
                slug = fn[:-3]
                raw = open(os.path.join(cdir, fn), encoding="utf8", errors="replace").read()
                meta, body = bd.parse_frontmatter(raw)
                examples = len(re.findall(r"(?:~~~|```)\s*(?:sdparse|conllu)\b", body))
                data[cat][slug][code] = {
                    "title": meta.get("title") or slug.rstrip("_").replace("-", ":"),
                    "shortdef": meta.get("shortdef", ""),
                    "body": body.strip(),
                    "words": len(body.split()),
                    "examples": examples,
                }
    return data


def ensure_editable_item_texts(cat, slug, title, items_by_lang, inv, reset=False):
    texts_dir = os.path.join(RECAP_DIR, cat, "texts")
    os.makedirs(texts_dir, exist_ok=True)
    path = os.path.join(texts_dir, f"{slug}.md")
    if os.path.exists(path) and not reset:
        return path

    lines = [
        f"<!-- Editable language-specific texts for `{cat}/{title}` -->",
        "<!-- Add inline team notes on their own line using: @NoteYourName: comment -->",
        "",
    ]
    for code in LANG_CODES:
        if code not in items_by_lang:
            continue
        lname = LANG_META[code][0]
        rec = items_by_lang[code]
        cleaned = bd.transform_ud_markdown(rec["body"], code, cat, inv)
        # Demote internal headings so ## is strictly reserved for language headers
        cleaned = re.sub(
            r"^#{1,4}\s+(.+)$",
            lambda hm: f"**{hm.group(1).strip()}**",
            cleaned,
            flags=re.M,
        )
        lines.append(f"## {lname} (`{code}`)")
        lines.append("")
        if rec["shortdef"]:
            lines.append(f"*Shortdef: {rec['shortdef']}* · [Open original page](/languages/{code}/{cat}/{slug})")
        else:
            lines.append(f"[Open original page](/languages/{code}/{cat}/{slug})")
        lines.append("")
        lines.append(cleaned.strip())
        lines.append("")

    open(path, "w", encoding="utf8").write("\n".join(lines).rstrip() + "\n")
    return path


def render_expandable_texts(cat, slug, texts_path, open_by_default=False):
    raw = open(texts_path, encoding="utf8").read()
    raw_clean = re.sub(r"^<!--[\s\S]*?-->\s*", "", raw, flags=re.M).strip()
    parts = re.split(r"(?m)^(?=##\s+)", raw_clean)

    top_intro = ""
    lang_blocks = []
    total_notes = 0

    for part in parts:
        part = part.strip()
        if not part:
            continue
        if part.startswith("## "):
            nl = part.find("\n")
            heading = part[3:nl].strip() if nl != -1 else part[3:].strip()
            body = part[nl + 1 :].strip() if nl != -1 else ""
            rendered_body, n_notes = render_notes_in_markdown(body)
            total_notes += n_notes
            lang_blocks.append((heading, rendered_body, n_notes, len(body.split())))
        else:
            rendered_top, n_notes = render_notes_in_markdown(part)
            total_notes += n_notes
            top_intro = rendered_top

    note_badge = (
        f' · <span class="ud-note-tag">{total_notes} team note{"s" if total_notes != 1 else ""}</span>'
        if total_notes
        else ""
    )
    rel_texts = f"ud-structure/recap/{cat}/texts/{slug}.md"

    out = [
        "## Language-Specific Documentation Compared",
        "",
        f"Editable source on GitHub: [`docs/{rel_texts}`]({GITHUB_BLOB}/docs/{rel_texts}) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.",
        "",
    ]
    if top_intro:
        out += [top_intro, ""]

    open_attr = " open" if open_by_default else ""
    out.append(f'<details class="ud-texts-box"{open_attr}>')
    out.append(
        f"<summary>Compare full documentation texts ({len(lang_blocks)} language{'s' if len(lang_blocks) != 1 else ''}{note_badge})</summary>"
    )
    out.append("")

    for heading, rendered_body, n_notes, wc in lang_blocks:
        pill = (
            f' <span class="ud-note-tag">{n_notes} note{"s" if n_notes != 1 else ""}</span>'
            if n_notes
            else ""
        )
        heading_html = re.sub(r"`([^`]+)`", r"<code>\1</code>", html_lib.escape(heading))
        inner_open = " open" if len(lang_blocks) <= 3 else ""
        out.append(f"<details{inner_open}>")
        out.append(f"<summary><strong>{heading_html}</strong> — {wc:,} words{pill}</summary>")
        out.append("")
        out.append(rendered_body)
        out.append("")
        out.append("</details>")
        out.append("")

    out.append("</details>")
    out.append("")
    return "\n".join(out)


def load_universal_defs():
    if os.path.exists(UDEFS_PATH):
        return json.load(open(UDEFS_PATH, encoding="utf8"))
    return {"pos": {}, "feat": {}, "dep": {}}


def render_ud_general_block(cat, slug, title, udefs):
    cat_defs = udefs.get(cat, {})
    # Direct match (handling AUX_ / aux_ / exact slug)
    rec = cat_defs.get(slug)
    if not rec and cat == "pos":
        rec = cat_defs.get(title.rstrip("_")) or cat_defs.get(f"{title.rstrip('_')}_")
    if not rec and cat == "dep":
        rec = cat_defs.get(title.replace(":", "-"))

    lines = ["## UD General Definition", ""]
    if rec:
        sd = f" — *{rec['shortdef']}*" if rec.get("shortdef") else ""
        lines.append(f"**`{rec['title']}`**{sd} ([UD General ↗]({rec['url']}))")
        lines.append("")
        if rec.get("values"):
            vals = ", ".join(f"`{v}`" for v in rec["values"])
            lines.append(f"**Universal values:** {vals}")
            lines.append("")
        if rec.get("definition"):
            # Render definition as clean blockquote (unless it contains a markdown table like iobj WARNING)
            if "|---" in rec["definition"]:
                lines.append(rec["definition"])
            else:
                quoted = "\n".join(f"> {ln}" if ln.strip() else ">" for ln in rec["definition"].splitlines())
                lines.append(quoted)
            lines.append("")
        return "\n".join(lines), rec["url"]

    # Fallback for subtypes / layered features: show base universal definition!
    if cat == "dep" and ":" in title:
        base = title.split(":")[0]
        base_rec = cat_defs.get(base) or cat_defs.get(f"{base}_")
        if base_rec:
            lines.append(
                f"*Language-specific subtype of universal relation **`{base_rec['title']}`** ({base_rec.get('shortdef', '')}) — not defined as a separate universal page in UD General ([`{base}` in UD General ↗]({base_rec['url']})).*"
            )
            lines.append("")
            if base_rec.get("definition"):
                quoted = "\n".join(f"> {ln}" if ln.strip() else ">" for ln in base_rec["definition"].splitlines())
                lines.append(quoted)
                lines.append("")
            return "\n".join(lines), base_rec["url"]

    if cat == "feat" and ("-" in slug or "[" in title):
        base = slug.split("-")[0]
        base_rec = cat_defs.get(base)
        if base_rec:
            lines.append(
                f"*Layered variant of universal feature **`{base_rec['title']}`** ({base_rec.get('shortdef', '')}) — see [UD Layered Features ↗](https://universaldependencies.org/u/overview/feat-layers.html) and [`{base}` in UD General ↗]({base_rec['url']}).*"
            )
            lines.append("")
            if base_rec.get("definition"):
                quoted = "\n".join(f"> {ln}" if ln.strip() else ">" for ln in base_rec["definition"].splitlines())
                lines.append(quoted)
                lines.append("")
            return "\n".join(lines), base_rec["url"]

    # Language-specific feature or relation with no universal counterpart
    fallback_url = ud_general_url(cat, slug, title)
    lines.append(
        f"> *Language-specific {cat} page — **`{title}`** is not part of the universal UD inventory (see [UD General `{cat}` index ↗]({fallback_url})).*"
    )
    lines.append("")
    return "\n".join(lines), fallback_url


GREW_QUERY_META = {
    "q01-part-tag": "01. PART tag usage & lemma inventory",
    "q02-iobj-vs-obl-arg": "02. Indirect objects: iobj vs. obl:arg & nominal iobj",
    "q03-clitic-features": "03. Clitic pronoun feature encoding (Clitic / Strength / PrepCase)",
    "q04-aux-and-modals": "04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) & stale auxpass",
    "q05-copula-constructions": "05. Copula constructions (cop lemma inventory)",
    "q06-negation-polarity": "06. Negation (Polarity=Neg, PronType=Neg, advmod:neg, French ne)",
    "q07-expletives-se": "07. Pronominals & expletives (expl and expl:* subtypes)",
    "q08-possessives-det": "08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)",
    "q09-layered-features": "09. Layered features ([psor], [lex], [cxtx])",
    "q10-participles-and-gerunds": "10. Participles & gerunds (VERB vs. ADJ vs. NOUN)",
    "q11-relative-clauses": "11. Relative clauses (acl:relcl & *:relcl extensions)",
    "q12-comparatives-and-degree": "12. Comparative constructions (advcl:cmp & Degree=Cmp|Sup|Abs)",
    "q13-clefts-and-reported-speech": "13. Cleft sentences & reported speech (advcl:cleft, ccomp:reported vs. ccomp:speech)",
    "q14-xcomp-vs-advcl": "14. Subordination: xcomp vs. advcl, advcl:pred, and acl:inf",
    "q15-mwe-and-divergent-relations": "15. MWEs & inconsistently used relations (fixed, flat, compound, appos, list, dislocated)",
    "q16-foreign-and-typos": "16. Foreign expressions, typos & spoken disfluencies",
    "q17-dom-and-nominal-case": "17. Differential Object Marking (DOM) & nominal Case",
    "q18-regional-and-historical-extensions": "18. Regional, historical & morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)",
}

RECAP_GREW_MAP = {
    # POS tags
    ("pos", "PART"): ["q01-part-tag", "q06-negation-polarity"],
    ("pos", "AUX_"): ["q04-aux-and-modals", "q05-copula-constructions"],
    ("pos", "VERB"): ["q10-participles-and-gerunds", "q04-aux-and-modals"],
    ("pos", "ADJ"): ["q10-participles-and-gerunds", "q12-comparatives-and-degree"],
    ("pos", "DET"): ["q08-possessives-det"],
    ("pos", "PRON"): ["q03-clitic-features", "q07-expletives-se", "q08-possessives-det"],
    ("pos", "ADV"): ["q06-negation-polarity", "q12-comparatives-and-degree"],
    ("pos", "NOUN"): ["q10-participles-and-gerunds", "q17-dom-and-nominal-case"],
    ("pos", "PROPN"): ["q15-mwe-and-divergent-relations", "q17-dom-and-nominal-case"],
    ("pos", "X"): ["q16-foreign-and-typos"],
    # Features
    ("feat", "Clitic"): ["q03-clitic-features"],
    ("feat", "Strength"): ["q03-clitic-features"],
    ("feat", "PrepCase"): ["q03-clitic-features"],
    ("feat", "Polarity"): ["q06-negation-polarity"],
    ("feat", "PronType"): ["q06-negation-polarity"],
    ("feat", "Poss"): ["q08-possessives-det"],
    ("feat", "Number-psor"): ["q09-layered-features"],
    ("feat", "Person-psor"): ["q09-layered-features"],
    ("feat", "VerbForm"): ["q10-participles-and-gerunds"],
    ("feat", "Degree"): ["q12-comparatives-and-degree"],
    ("feat", "Foreign"): ["q16-foreign-and-typos"],
    ("feat", "Case"): ["q17-dom-and-nominal-case"],
    ("feat", "Voice"): ["q18-regional-and-historical-extensions"],
    ("feat", "Polite"): ["q18-regional-and-historical-extensions"],
    ("feat", "Reflex"): ["q07-expletives-se"],
    # Syntactic relations & subtypes
    ("dep", "iobj"): ["q02-iobj-vs-obl-arg"],
    ("dep", "obl-arg"): ["q02-iobj-vs-obl-arg"],
    ("dep", "aux_"): ["q04-aux-and-modals"],
    ("dep", "aux-pass"): ["q04-aux-and-modals"],
    ("dep", "aux-tense"): ["q04-aux-and-modals"],
    ("dep", "aux-caus"): ["q04-aux-and-modals"],
    ("dep", "cop"): ["q05-copula-constructions"],
    ("dep", "advmod-neg"): ["q06-negation-polarity"],
    ("dep", "expl"): ["q07-expletives-se"],
    ("dep", "expl-pv"): ["q07-expletives-se"],
    ("dep", "expl-pass"): ["q07-expletives-se"],
    ("dep", "expl-impers"): ["q07-expletives-se"],
    ("dep", "expl-subj"): ["q07-expletives-se"],
    ("dep", "expl-poss"): ["q07-expletives-se"],
    ("dep", "expl-comp"): ["q07-expletives-se"],
    ("dep", "det"): ["q08-possessives-det"],
    ("dep", "det-poss"): ["q08-possessives-det"],
    ("dep", "det-predet"): ["q08-possessives-det"],
    ("dep", "acl-relcl"): ["q11-relative-clauses"],
    ("dep", "advcl-relcl"): ["q11-relative-clauses"],
    ("dep", "ccomp-relcl"): ["q11-relative-clauses"],
    ("dep", "csubj-relcl"): ["q11-relative-clauses"],
    ("dep", "advcl-cmp"): ["q12-comparatives-and-degree"],
    ("dep", "advcl-cleft"): ["q13-clefts-and-reported-speech"],
    ("dep", "ccomp-reported"): ["q13-clefts-and-reported-speech"],
    ("dep", "ccomp-speech"): ["q13-clefts-and-reported-speech"],
    ("dep", "xcomp"): ["q14-xcomp-vs-advcl"],
    ("dep", "advcl"): ["q14-xcomp-vs-advcl"],
    ("dep", "advcl-pred"): ["q14-xcomp-vs-advcl"],
    ("dep", "acl-inf"): ["q14-xcomp-vs-advcl"],
    ("dep", "fixed"): ["q15-mwe-and-divergent-relations"],
    ("dep", "flat"): ["q15-mwe-and-divergent-relations"],
    ("dep", "flat-name"): ["q15-mwe-and-divergent-relations"],
    ("dep", "compound"): ["q15-mwe-and-divergent-relations"],
    ("dep", "appos"): ["q15-mwe-and-divergent-relations"],
    ("dep", "list"): ["q15-mwe-and-divergent-relations"],
    ("dep", "dislocated"): ["q15-mwe-and-divergent-relations"],
    ("dep", "flat-foreign"): ["q16-foreign-and-typos"],
    ("dep", "goeswith"): ["q16-foreign-and-typos"],
    ("dep", "reparandum"): ["q16-foreign-and-typos"],
    ("dep", "conj-reform"): ["q16-foreign-and-typos"],
    ("dep", "obj"): ["q17-dom-and-nominal-case"],
    ("dep", "case"): ["q17-dom-and-nominal-case"],
    ("dep", "case-det"): ["q18-regional-and-historical-extensions"],
    ("dep", "cc-nc"): ["q18-regional-and-historical-extensions"],
    ("dep", "obj-advneg"): ["q18-regional-and-historical-extensions"],
    ("dep", "discourse-enunc"): ["q18-regional-and-historical-extensions"],
    ("dep", "obl-pmod"): ["q18-regional-and-historical-extensions"],
}


GREW_QUERY_PRIMARY = {
    "q01-part-tag": ("11-pos-tags", "3.1 POS tags"),
    "q02-iobj-vs-obl-arg": ("07-simple-clauses", "2.2 Simple clauses"),
    "q03-clitic-features": ("12-features", "3.2 Features"),
    "q04-aux-and-modals": ("07-simple-clauses", "2.2 Simple clauses"),
    "q05-copula-constructions": ("07-simple-clauses", "2.2 Simple clauses"),
    "q06-negation-polarity": ("07-simple-clauses", "2.2 Simple clauses"),
    "q07-expletives-se": ("07-simple-clauses", "2.2 Simple clauses"),
    "q08-possessives-det": ("06-nominals", "2.1 Nominals"),
    "q09-layered-features": ("13-layered-features", "3.3 Layered features"),
    "q10-participles-and-gerunds": ("02-morphology", "1.2 Morphology"),
    "q11-relative-clauses": ("08-complex-clauses", "2.3 Complex clauses"),
    "q12-comparatives-and-degree": ("09-comparatives", "2.4 Comparative constructions"),
    "q13-clefts-and-reported-speech": ("10-other-constructions", "2.5 Other constructions"),
    "q14-xcomp-vs-advcl": ("08-complex-clauses", "2.3 Complex clauses"),
    "q15-mwe-and-divergent-relations": ("14-syntactic-relations", "3.4 Syntactic relations"),
    "q16-foreign-and-typos": ("05-typos", "1.5 Typos & errors"),
    "q17-dom-and-nominal-case": ("06-nominals", "2.1 Nominals"),
    "q18-regional-and-historical-extensions": ("14-syntactic-relations", "3.4 Syntactic relations"),
}


def render_grew_link_box(cat, slug):
    qslugs = RECAP_GREW_MAP.get((cat, slug), [])
    if not qslugs:
        return ""
    esc = html_lib.escape
    items = []
    for qs in qslugs:
        primary_sec, primary_label = GREW_QUERY_PRIMARY[qs]
        href = f"#/ud-structure/{esc(primary_sec)}?id={esc(qs)}"
        items.append(
            f'<li><a href="{href}">{esc(GREW_QUERY_META[qs])}</a> <em>({esc(primary_label)})</em></li>'
        )
    return (
        '<div class="grew-link-box">'
        '<div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>'
        "See empirical corpus counts and matched sentences across Romance:"
        f'<ul>{"".join(items)}</ul>'
        "</div>\n"
    )


def render_item_page(cat, slug, items_by_lang, inv, udefs, reset_texts=False):
    cat_titles = {"pos": "POS Tag", "feat": "Morphological Feature", "dep": "Syntactic Relation"}
    cat_back = {"pos": "POS Tags Recap", "feat": "Features Recap", "dep": "Syntactic Relations Recap"}

    title = display_label(cat, slug, items_by_lang)
    ud_block, ud_url = render_ud_general_block(cat, slug, title, udefs)
    grew_box = render_grew_link_box(cat, slug)
    present_langs = [c for c in LANG_CODES if c in items_by_lang]
    missing_langs = [c for c in LANG_CODES if c not in items_by_lang]

    texts_path = ensure_editable_item_texts(cat, slug, title, items_by_lang, inv, reset=reset_texts)

    lines = [
        f"# `{title}` — {cat_titles[cat]} Comparison",
        "",
        f"[← Back to {cat_back[cat]}](/ud-structure/recap/{cat}) · [UD Structure Index](/ud-structure/) · [UD General ↗]({ud_url})",
        "",
        ud_block,
    ]
    if grew_box:
        lines.append(grew_box)
    lines += [
        f"**Documented in {len(present_langs)}/14 curated varieties**: "
        + ", ".join(f"[`{c}`](/languages/{c}/{cat}/{slug})" for c in present_langs),
        "",
    ]
    if missing_langs:
        lines += [
            f"No dedicated `{cat}/{slug}.md` page in: " + ", ".join(f"`{c}`" for c in missing_langs),
            "",
        ]

    lines += [
        "## Short Definitions & Scope Across Languages",
        "",
        "| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |",
        "|---|---|---|---|---:|---:|---|",
    ]
    for c in present_langs:
        lname, tier = LANG_META[c]
        rec = items_by_lang[c]
        sd = (rec["shortdef"] or "—").replace("|", "\\|")
        lines.append(
            f"| **{lname}** | `{c}` | {tier} | {sd} | {rec['words']:,} | {rec['examples']} | [`{c}/{cat}/{slug}`](/languages/{c}/{cat}/{slug}) |"
        )
    lines.append("")

    # Open outer details automatically when comparing <= 4 languages (e.g. det:poss in it & scn!)
    lines.append(render_expandable_texts(cat, slug, texts_path, open_by_default=(len(present_langs) <= 4)))

    out_dir = os.path.join(RECAP_DIR, cat)
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, f"{slug}.md"), "w", encoding="utf8").write("\n".join(lines))
    return title, len(present_langs)


def build_category_matrix(cat, cat_data):
    lang_hdr = " | ".join(f"[`{c}`](/languages/{c}/)" for c in LANG_CODES)
    align = "|".join(":---:" for _ in LANG_CODES)

    def make_table(slugs, extra_col=None):
        if extra_col:
            hdr = f"| Page | {extra_col} | {lang_hdr} | Langs |"
            sep = f"|---|---|{align}|---:|"
        else:
            hdr = f"| Page | {lang_hdr} | Langs |"
            sep = f"|---|{align}|---:|"
        rows = [hdr, sep]
        for slug in slugs:
            items = cat_data[slug]
            title = display_label(cat, slug, items)
            marks = ["✓" if c in items else "-" for c in LANG_CODES]
            cnt = sum(1 for m in marks if m == "✓")
            link = f"[`{title}`](/ud-structure/recap/{cat}/{slug})"
            if extra_col == "Status":
                base = title.split("[")[0].split("-")[0]
                badge = "Universal" if base in bd.UNIVERSAL_FEATS else "**Language-specific**"
                rows.append(f"| {link} | {badge} | " + " | ".join(marks) + f" | **{cnt}/14** |")
            else:
                rows.append(f"| {link} | " + " | ".join(marks) + f" | **{cnt}/14** |")
        return "\n".join(rows)

    all_slugs = sorted(cat_data.keys(), key=lambda s: display_label(cat, s, cat_data[s]).lower())

    if cat == "pos":
        md = [
            "# POS Tags — Page-by-Page Recap (`pos/*.md`)",
            "",
            "[← Back to Specific Pages Recap](/ud-structure/recap/) · [3.1 POS tags overview](/ud-structure/11-pos-tags) · [UD General POS ↗](https://universaldependencies.org/u/pos/index.html)",
            "",
            f"All **{len(all_slugs)} Universal POS tag pages** documented across the 14 curated Romance varieties. Click any tag to compare all language-specific texts side-by-side (with `@NoteAuthor:` annotation support).",
            "",
            make_table(all_slugs),
            "",
        ]
    elif cat == "feat":
        shared = [s for s in all_slugs if len(cat_data[s]) >= 2]
        single = [s for s in all_slugs if len(cat_data[s]) == 1]
        md = [
            "# Morphological Features — Page-by-Page Recap (`feat/*.md`)",
            "",
            "[← Back to Specific Pages Recap](/ud-structure/recap/) · [3.2 Features overview](/ud-structure/12-features) · [UD General Features ↗](https://universaldependencies.org/u/feat/index.html)",
            "",
            f"All **{len(all_slugs)} feature pages** documented across the 14 curated Romance varieties (**{len(shared)}** documented in ≥2 languages, **{len(single)}** in 1 language only). Click any feature to compare all language-specific documentation texts.",
            "",
            f"## Features Documented in ≥2 Languages ({len(shared)})",
            "",
            make_table(shared, extra_col="Status"),
            "",
            f"## Features Documented in 1 Language Only ({len(single)})",
            "",
            make_table(single, extra_col="Status"),
            "",
        ]
    else:
        base_rels = [s for s in all_slugs if "-" not in s]
        shared_sub = [s for s in all_slugs if "-" in s and len(cat_data[s]) >= 2]
        single_sub = [s for s in all_slugs if "-" in s and len(cat_data[s]) == 1]
        md = [
            "# Syntactic Relations & Subtypes — Page-by-Page Recap (`dep/*.md`)",
            "",
            "[← Back to Specific Pages Recap](/ud-structure/recap/) · [3.4 Syntactic relations overview](/ud-structure/14-syntactic-relations) · [UD General Relations ↗](https://universaldependencies.org/u/dep/index.html)",
            "",
            f"All **{len(all_slugs)} relation pages** documented across the 14 curated Romance varieties: **{len(base_rels)}** universal base relations, **{len(shared_sub)}** subtypes shared by ≥2 languages (e.g., `det:poss`, `acl:relcl`, `aux:pass`, `expl:pass`, `obl:arg`, `ccomp:reported`), and **{len(single_sub)}** single-language subtypes. Click any relation to compare the language-specific texts side-by-side.",
            "",
            f"## Subtypes Shared by ≥2 Languages ({len(shared_sub)})",
            "",
            make_table(shared_sub),
            "",
            f"## Universal Base Relations ({len(base_rels)})",
            "",
            make_table(base_rels),
            "",
            f"## Single-Language Subtypes ({len(single_sub)})",
            "",
            make_table(single_sub),
            "",
        ]

    open(os.path.join(RECAP_DIR, f"{cat}.md"), "w", encoding="utf8").write("\n".join(md))


def main():
    reset_texts = "--reset-texts" in sys.argv[1:]
    os.makedirs(RECAP_DIR, exist_ok=True)

    inv = bd.collect_inventory()
    udefs = load_universal_defs()
    data = collect_specific_pages()

    counts = {}
    for cat in ("pos", "feat", "dep"):
        cat_data = data[cat]
        for slug, items_by_lang in sorted(cat_data.items()):
            render_item_page(cat, slug, items_by_lang, inv, udefs, reset_texts=reset_texts)
        build_category_matrix(cat, cat_data)
        multi = sum(1 for v in cat_data.values() if len(v) >= 2)
        counts[cat] = (len(cat_data), multi, len(cat_data) - multi)

    # Write docs/ud-structure/recap/README.md
    index_md = f"""# Specific UD Pages Recap (`pos/`, `feat/`, `dep/`)

[← Back to UD Guidelines Structure](/ud-structure/)

Page-by-page cross-Romance comparison of every individual **POS tag**, **morphological feature**, and **dependency relation / subtype** that has a dedicated documentation page in `romance-docs/` (synced to UD v2.19).

Click any category below to browse the `✓` / `-` matrix and open the side-by-side text comparison for any specific page (for example, [`det:poss`](/ud-structure/recap/dep/det-poss), [`iobj`](/ud-structure/recap/dep/iobj), [`Clitic`](/ud-structure/recap/feat/Clitic), or [`AUX`](/ud-structure/recap/pos/AUX_)):

| Category | Total Unique Pages | Shared by ≥2 Languages | Single-Language Only | Recap Matrix |
|---|---:|---:|---:|---|
| **POS tags** (`pos/*.md`) | **{counts['pos'][0]}** | {counts['pos'][1]} | {counts['pos'][2]} | [Open POS Recap →](/ud-structure/recap/pos) |
| **Features** (`feat/*.md`) | **{counts['feat'][0]}** | {counts['feat'][1]} | {counts['feat'][2]} | [Open Features Recap →](/ud-structure/recap/feat) |
| **Syntactic relations & subtypes** (`dep/*.md`) | **{counts['dep'][0]}** | {counts['dep'][1]} | {counts['dep'][2]} | [Open Relations & Subtypes Recap →](/ud-structure/recap/dep) |

All per-item comparison texts live in editable files under `docs/ud-structure/recap/<cat>/texts/<slug>.md` and support inline `@NoteYourName: ...` annotations (run `python3 scripts/build_specific_recap.py` after editing).
"""
    open(os.path.join(RECAP_DIR, "README.md"), "w", encoding="utf8").write(index_md)

    tot = sum(c[0] for c in counts.values())
    print(f"Generated docs/ud-structure/recap/ (3 matrices + {tot} individual comparison pages: pos={counts['pos'][0]}, feat={counts['feat'][0]}, dep={counts['dep'][0]}).")


if __name__ == "__main__":
    main()
