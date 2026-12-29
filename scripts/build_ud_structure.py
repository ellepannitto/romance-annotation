#!/usr/bin/env python3
"""
Mirrors the exact official Universal Dependencies Guidelines index
(https://universaldependencies.org/guidelines.html) under docs/ud-structure/
and exports research/outputs/ud_structure_coverage.csv.

For each of the 16 official UD sections, renders docs/ud-structure/<slug>.md with:
  1. UD General Reference
  2. Which Romance Languages Specify This Section? (binary ✓ / - table)
  3. Expandable Language-Specific Texts Compared — sourced from an editable file
     docs/ud-structure/texts/<slug>.md where collaborators can add inline notes
     using `@NoteAuthor: comment` (e.g. `@NoteLudovica: ...`), rendered as styled
     callout boxes on the page.
  4. Cross-Language & UD General Comparison Matrix — sourced from an editable CSV
     docs/ud-structure/tables/<slug>.csv with items on rows and UD + 14 languages
     on color-coded columns (+ a `notes` column for decisions).

SAFETY:
  - NEVER touches docs/README.md or docs/_sidebar.md.
  - NEVER overwrites existing docs/ud-structure/texts/*.md or tables/*.csv
    (pass --reset-texts or --reset-tables only if you explicitly want to recreate them).
"""

import csv
import html as html_lib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROMANCE_DOCS = os.path.join(ROOT, "romance-docs")
DOCS_DIR = os.path.join(ROOT, "docs")
UD_STRUCT_DIR = os.path.join(DOCS_DIR, "ud-structure")
TEXTS_DIR = os.path.join(UD_STRUCT_DIR, "texts")
TABLES_DIR = os.path.join(ROOT, "data", "ud-structure")
GREW_FRAGMENTS_DIR = os.path.join(ROOT, "data", "grew-results", "fragments")
OUT_DIR = TABLES_DIR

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
LANG_NAMES = {c: n for c, n, _ in CURATED_LANGS}
CSV_COLS = ["item", "notes", "UD"] + LANG_CODES

NOTE_RE = re.compile(r"^@Note([A-Za-z0-9_-]*):\s*(.+)$")


def parse_sections(md_text):
    _, body = bd.parse_frontmatter(md_text)
    lines = body.split("\n")
    sections = []
    cur_h2 = ""
    cur_level = 0
    cur_heading = "(intro)"
    buf = []

    def flush():
        txt = "\n".join(buf).strip()
        if cur_level > 0 or txt:
            sections.append((cur_level, cur_heading, cur_h2, txt))

    for line in lines:
        m2 = re.match(r"^##\s+(.+)$", line)
        m3 = re.match(r"^###\s+(.+)$", line)
        if m2:
            flush()
            cur_h2 = m2.group(1).strip()
            cur_level = 2
            cur_heading = cur_h2
            buf = []
        elif m3:
            flush()
            cur_level = 3
            cur_heading = m3.group(1).strip()
            buf = []
        else:
            buf.append(line)
    flush()
    return sections


def load_all_language_docs():
    data = {}
    for code, name, tier in CURATED_LANGS:
        ldir = os.path.join(ROMANCE_DOCS, code)
        idx_path = os.path.join(ldir, "index.md")
        secs = parse_sections(open(idx_path, encoding="utf8", errors="replace").read()) if os.path.exists(idx_path) else []
        extra_files = {}
        if os.path.isdir(ldir):
            for fn in sorted(os.listdir(ldir)):
                if fn.endswith(".md") and fn != "index.md" and not fn.endswith("-index.md"):
                    _, body = bd.parse_frontmatter(open(os.path.join(ldir, fn), encoding="utf8", errors="replace").read())
                    extra_files[fn] = body.strip()
        subpages = {"pos": {}, "feat": {}, "dep": {}}
        for cat in ("pos", "feat", "dep"):
            cdir = os.path.join(ldir, cat)
            if os.path.isdir(cdir):
                for fn in sorted(os.listdir(cdir)):
                    if fn.endswith(".md"):
                        slug = fn[:-3]
                        _, body = bd.parse_frontmatter(open(os.path.join(cdir, fn), encoding="utf8", errors="replace").read())
                        subpages[cat][slug] = body.strip()
        data[code] = {
            "code": code,
            "name": name,
            "tier": tier,
            "sections": secs,
            "extra_files": extra_files,
            "subpages": subpages,
        }
    return data


def match_spec(lang_data, spec):
    excerpts = []
    matched_headings = []
    extra_matched = []
    sub_matched = []

    for lvl, heading, parent_h2, txt in lang_data["sections"]:
        if not txt.strip():
            continue
        for rx in spec.get("heading_regexes", []):
            if re.search(rx, heading, re.I):
                matched_headings.append(heading if lvl == 2 else f"{parent_h2} › {heading}")
                excerpts.append((f"`index.md` — {heading}", txt))
                break

    for ef in spec.get("extra_files", []):
        if isinstance(ef, tuple):
            fname, sub_rx = ef
            if fname in lang_data["extra_files"]:
                body = lang_data["extra_files"][fname]
                chunks = re.split(r"(?m)^(?=##\s+)", body)
                picked = [c.strip() for c in chunks if re.match(r"^##\s+", c) and re.search(sub_rx, c.splitlines()[0], re.I)]
                if picked:
                    extra_matched.append(fname)
                    excerpts.append((f"`{fname}` (matched section)", "\n\n".join(picked)))
        else:
            if ef in lang_data["extra_files"]:
                extra_matched.append(ef)
                excerpts.append((f"`{ef}`", lang_data["extra_files"][ef]))

    for cat, pred in spec.get("subpage_filters", []):
        for slug, body in lang_data["subpages"].get(cat, {}).items():
            if pred(slug, body):
                sub_matched.append((cat, slug))
                if spec.get("embed_subpage_excerpts") and len(excerpts) < 4:
                    excerpts.append((f"`{cat}/{slug}.md`", body))

    para_rx = spec.get("index_para_regex")
    if para_rx:
        for lvl, heading, parent_h2, txt in lang_data["sections"]:
            matching_lines = [ln for ln in txt.splitlines() if re.search(para_rx, ln, re.I)]
            if matching_lines:
                label = heading if lvl == 2 else f"{parent_h2} › {heading}"
                if label not in matched_headings:
                    matched_headings.append(f"{label} (mention)")
                    excerpts.append((f"`index.md` — {label} (relevant lines)", "\n".join(matching_lines)))

    words = sum(len(t.split()) for _, t in excerpts)
    return {
        "headings": matched_headings,
        "extra_files": extra_matched,
        "subpages": sub_matched,
        "excerpts": excerpts,
        "words": words,
    }


def make_row(item, ud, vals=None, default="-", notes=""):
    """Helper to build a complete CSV row dict across UD + all 14 Romance languages."""
    row = {"item": item, "notes": notes, "UD": ud}
    for c in LANG_CODES:
        row[c] = default
    if vals:
        for k, v in vals.items():
            if k in row:
                row[k] = v
    return row


def make_specs():
    return [
        # =====================================================================
        # GROUP I: BASIC PRINCIPLES
        # =====================================================================
        {
            "group": "Basic principles",
            "slug": "01-tokenization",
            "ud_num": "1.1",
            "title": "Tokenization and word segmentation",
            "ud_url": "https://universaldependencies.org/u/overview/tokenization.html",
            "heading_regexes": [r"^Tokeni[sz]ation", r"^Sentence segmentation$"],
            "extra_files": ["tokenization.md"],
            "subpage_filters": [],
            "ud_general": (
                "UD adopts a **lexicalist** notion of syntactic word distinct from orthographic tokens. Multi-word tokens (`i-j` lines in CoNLL-U) "
                "split clitics and morphophonological contractions (e.g. preposition + article fusions) into separate syntactic words; words with spaces "
                "are allowed only for closed classes such as formatted numbers."
            ),
            "default_rows": [
                make_row(
                    "Preposition + article contractions (MWT)",
                    "Split via MWT (`ADP` + `DET`)",
                    {
                        "ca": "Split (`al`, `del`)",
                        "es": "Split (`al`, `del`)",
                        "fr": "Split (`au`, `aux`; `du`/`des` conditional)",
                        "gl": "Split (`ao`, `polo`; flags ambiguous `dese`)",
                        "it": "Split (`nella`, `del`, `all'`)",
                        "pt": "Split (`do`, `no`)",
                        "ro": "N/A (enclitic definite suffix on noun)",
                        "lij": "Split (`inta`, `pe-o`, `scê`); partitives kept single `DET`",
                        "oc": "Split (`dau`, `als`, `pel`)",
                        "sc": "Not used for ADP+DET (MWTs only verb+clitic)",
                        "scn": "Split def & indef (`â`, `dû`, `ôn`)",
                        "fro": "Unsplit per docs (`sin`) + composite labels",
                        "frm": "Unsettled (`dudit` flagged as TODO)",
                        "pro": "Split (`del`, `dels`)",
                    },
                ),
                make_row(
                    "Verb + enclitic / mesoclitic pronouns (MWT)",
                    "Split clitics off host verb via MWT",
                    {
                        "ca": "Split hyphenated (`convertir-se`, `fer-ho`)",
                        "es": "Split (`convertirse`, `hacerlo`)",
                        "fr": "Preverbal clitics separate; inverted `-il` hyphenated",
                        "gl": "Split attached enclitics (`cómeos`, `dixéronvolo`)",
                        "it": "Split enclitics (`dammelo`, `leggerlo`)",
                        "pt": "Split enclisis & mesoclisis (`contar-lhe-ei`)",
                        "ro": "Hyphenated clitics split at punctuation (`ne-am`)",
                        "lij": "Split enclitics (`fâlo`, `anâsene`)",
                        "oc": "Not detailed",
                        "sc": "Split enclitics (`daemilu` = dae+mi+lu)",
                        "scn": "Split verb+clitic (`dimmillu`), clitic+clitic (`mâ`), enclitic subj (`pinzàvatu`)",
                        "fro": "Not detailed (contractions kept unsplit)",
                        "frm": "Not detailed",
                        "pro": "Not detailed (gap noted)",
                    },
                ),
                make_row(
                    "Apostrophes (elision / apheresis / apocope)",
                    "Language-specific; separate syntactic words",
                    {
                        "fr": "Split (`l'`, `d'`, `qu'`)",
                        "it": "Split (`l'`, `dell'`)",
                        "lij": "Split elision kept on elided form (`l'erbo` -> `l'` + `erbo`)",
                        "sc": "Elision (`un'ecantu`) & apheresis (`'e`, `'idda`) attached to affected word",
                        "scn": "Elision (`l'acqua`), apheresis (`'na`), apocope (`va'`)",
                    },
                ),
                make_row(
                    "Sentence segmentation policy",
                    "Standard orthographic sentences",
                    {
                        "it": "Dedicated `# Sentence splitting` in `tokenization.md`",
                        "fro": "Custom: one main clause per tree regardless of editorial punctuation",
                    },
                    default="Standard",
                ),
                make_row(
                    "Dedicated `tokenization.md` & doc accuracy",
                    "Dedicated `u/overview/tokenization.html`",
                    {
                        "fr": "Yes (`tokenization.md`)",
                        "gl": "Stub (`tokenization.md`, 17 words)",
                        "it": "Yes, but STALE claim 'no MWTs at all' (contradicts v2.19 data)",
                    },
                    default="In `index.md` only",
                ),
            ],
        },
        {
            "group": "Basic principles",
            "slug": "02-morphology",
            "ud_num": "1.2",
            "title": "Morphology",
            "ud_url": "https://universaldependencies.org/u/overview/morphology.html",
            "heading_regexes": [r"^Morphology$", r"^Tags$", r"^Features$", r"^Lemmas$", r"^Multiword expressions$"],
            "extra_files": ["morphology.md"],
            "subpage_filters": [],
            "ud_general": (
                "UD's morphological layer consists of three universal components: **lemmas** (canonical citation forms), **UPOS** (17 universal POS tags), "
                "and **morphological features** (`FEATS`, key=value pairs), plus optional language-specific `XPOS`."
            ),
            "default_rows": [
                make_row(
                    "Dedicated `morphology.md` page",
                    "`u/overview/morphology.html`",
                    {"es": "Yes (`morphology.md`)", "fr": "Yes (`morphology.md`)"},
                    default="No (`index.md` only)",
                ),
                make_row(
                    "Lemmatization rules documented",
                    "Canonical citation forms per POS",
                    {"pt": "Dedicated `### Lemmas` (nouns→sg, adj/det→m.sg, verbs→inf, PROPN cap)"},
                    default="Undocumented",
                ),
                make_row(
                    "Participle POS (`ADJ` vs. `VERB`)",
                    "Attributive = `ADJ`, verbal/passive = `VERB`",
                    {
                        "it": "Attributive participles = `ADJ`",
                        "pro": "Dependent-less participles = `ADJ`",
                        "ro": "Varies by treebank (`VERB`/`AUX` or `ADJ`)",
                        "frm": "Always `VERB` even without dependents (diverges from UD)",
                    },
                    default="Not explicitly contrasted",
                ),
                make_row(
                    "Completeness of UD `FEATS`",
                    "Full universal `FEATS` encouraged",
                    {
                        "gl": "`gl-CTG` uses FreeLing `XPOS` instead of UD `FEATS`",
                        "frm": "`Gender`/`Number`/`Person` omitted in `PROFITEROLE` (only in `ALTM`)",
                        "fro": "Uses custom `Morph=VFin/VInf/VPar`",
                    },
                    default="Standard UD `FEATS`",
                ),
            ],
        },
        {
            "group": "Basic principles",
            "slug": "03-syntax",
            "ud_num": "1.3",
            "title": "Syntax",
            "ud_url": "https://universaldependencies.org/u/overview/syntax.html",
            "heading_regexes": [r"^Syntax$", r"^Core Arguments", r"^Word Order and Core Arguments$", r"^Relations Overview$", r"^Relation Subtypes$"],
            "extra_files": ["syntax.md"],
            "subpage_filters": [],
            "ud_general": (
                "UD syntax is based on **primacy of content words** (function words like adpositions, auxiliaries, copulas, determiners, and subordinators "
                "depend on content heads), a three-way distinction between **core arguments**, **obliques**, and **modifiers**, and uniform treatment of "
                "coordination and clausal subordination."
            ),
            "default_rows": [
                make_row(
                    "Dedicated `syntax.md` page",
                    "`u/overview/syntax.html`",
                    {"fr": "Short pointer (57w)", "pt": "Short pointer (29w)"},
                    default="No (`index.md` only)",
                ),
                make_row(
                    "Prose syntax overview in `index.md`",
                    "Core args, non-verbal, complex clauses",
                    {
                        "ca": "Detailed (Core args, Non-verbal, Subordination, Relations)",
                        "es": "Detailed (Core args, Non-verbal, Relations)",
                        "fr": "Detailed (Core args, Relations table across 7 TBs)",
                        "ro": "Detailed (Core args, Non-verbal, Relations)",
                        "sc": "Structured (Word order & Core args, Copula, Subtypes)",
                    },
                    default="Minimal / subtype list only",
                ),
                make_row(
                    "Word order & pro-drop",
                    "Language-specific overview",
                    {
                        "ca": "SVO (SOV/OVS possible), pro-drop",
                        "es": "SVO, pro-drop",
                        "fr": "SVO, non-pro-drop",
                        "gl": "SVO tendency, free order, pro-drop",
                        "it": "SVO, pro-drop",
                        "pt": "SVO",
                        "ro": "SVO, pro-drop",
                        "lij": "SVO, subject clitics + bare NPs",
                        "oc": "Relatively free, pro-drop",
                        "sc": "SVO, pro-drop",
                        "scn": "SVO, pragmatically flexible, pro-drop",
                        "pro": "Free order, pro-drop",
                    },
                    default="Not discussed",
                ),
                make_row(
                    "Content-head exception: causative `faire`",
                    "Causative verb = `VERB` head + `xcomp`",
                    {"fr": "Diverges: `faire`/`refaire` = `AUX` (`aux:caus`) dependent on infinitive"},
                    default="Standard / undocumented",
                ),
            ],
        },
        {
            "group": "Basic principles",
            "slug": "04-enhanced-dependencies",
            "ud_num": "1.4",
            "title": "Enhanced dependencies",
            "ud_url": "https://universaldependencies.org/u/overview/enhanced-syntax.html",
            "heading_regexes": [r"enhanced"],
            "extra_files": [],
            "subpage_filters": [("dep", lambda s, b: bool(re.search(r"enhanced dependenc|enhanced representation|\bDEPS\b", b, re.I)))],
            "index_para_regex": r"enhanced dependenc|enhanced representation|\bDEPS\b",
            "embed_subpage_excerpts": True,
            "ud_general": (
                "Enhanced UD (`DEPS` column) adds explicit graphs for propagated conjuncts, shared subjects in `xcomp` control/raising, "
                "case-marked oblique labels (`obl:a`, `nmod:de`), relative pronoun coreference (`ref`), and empty ellipsis nodes (`i.1`)."
            ),
            "default_rows": [
                make_row(
                    "Enhanced UD documented in `romance-docs/`",
                    "Full spec in `u/overview/enhanced-syntax.html`",
                    {"pt": "Incidental mentions in `cop`, `orphan`, `xcomp`"},
                    default="Undocumented",
                ),
                make_row(
                    "Enhanced UD actually present in v2.19 treebanks",
                    "Optional `DEPS` column",
                    {
                        "ca": "100% (`ca-AnCora`)",
                        "es": "100% in `es-AnCora` (0% in GSD/PUD/COSER)",
                        "it": "100% in `it-ISDT` & `it-Old` (0% in other 9)",
                        "pt": "100% in `pt-Porttinari` (0% in other 9)",
                    },
                    default="0% in v2.19 treebanks",
                ),
            ],
        },
        {
            "group": "Basic principles",
            "slug": "05-typos",
            "ud_num": "1.5",
            "title": "Typos and other errors in underlying text",
            "ud_url": "https://universaldependencies.org/u/overview/typos.html",
            "heading_regexes": [r"typo|error|disfluenc"],
            "extra_files": [],
            "subpage_filters": [
                ("feat", lambda s, b: s in {"Typo", "Style"}),
                ("dep", lambda s, b: s in {"goeswith", "reparandum", "conj-reform", "parataxis-restart", "discourse-filler"}),
            ],
            "index_para_regex": r"\bTypo\b|\bgoeswith\b|\breparandum\b|disfluenc",
            "embed_subpage_excerpts": True,
            "ud_general": (
                "UD preserves original surface text without silently correcting it: spelling/orthographic errors are marked with `Typo=Yes` (and optional `CorrectForm` in `MISC`), "
                "erroneously split words use `goeswith`, and spoken speech disfluencies/repairs use `reparandum`."
            ),
            "default_rows": [
                make_row(
                    "`Typo=Yes` feature page",
                    "`Typo=Yes` + optional `CorrectForm` in `MISC`",
                    {},
                    default="No dedicated `feat/Typo.md`",
                ),
                make_row(
                    "`goeswith` documented",
                    "Erroneously split word tokens",
                    {"fr": "Yes (`dep/goeswith.md`)", "it": "Yes (`dep/goeswith.md`)", "pt": "Yes (`dep/goeswith.md`)"},
                ),
                make_row(
                    "`reparandum` & spoken repairs",
                    "`reparandum` for speech disfluencies",
                    {
                        "es": "`reparandum`",
                        "fr": "`reparandum` + `conj:reform` + `discourse:filler`",
                        "it": "`conj:reform` + `parataxis:restart` + `discourse:filler` (new in v2.19)",
                        "pt": "`reparandum`",
                    },
                ),
                make_row(
                    "Register / non-standard `Style` feature",
                    "Language-specific extension",
                    {"lij": "Dedicated `feat/Style.md` (new in v2.19)"},
                ),
            ],
        },
        # =====================================================================
        # GROUP II: ANNOTATION GUIDELINES
        # =====================================================================
        {
            "group": "Annotation guidelines",
            "slug": "06-nominals",
            "ud_num": "2.1",
            "title": "Nominals",
            "ud_url": "https://universaldependencies.org/u/overview/nominal-syntax.html",
            "heading_regexes": [r"^Nominal Features$", r"^Pronouns, Determiners, Quantifiers$"],
            "extra_files": [],
            "subpage_filters": [
                ("pos", lambda s, b: s in {"NOUN", "PROPN", "PRON", "DET", "ADJ", "NUM"}),
                ("dep", lambda s, b: s in {"nmod", "nmod-appos", "nmod-lmod", "nmod-spec", "amod", "det", "det-poss", "det-predet", "nummod", "appos", "case", "case-det", "flat", "flat-name", "compound"}),
            ],
            "ud_general": (
                "UD heads nominal phrases on the semantic noun (`NOUN`/`PROPN`/`PRON`), attaching adpositions via `case`, determiners/articles via `det`, "
                "adjectives via `amod`, nominal modifiers via `nmod`, numerals via `nummod`, appositions via `appos`, and multi-word proper names via `flat`."
            ),
            "default_rows": [
                make_row(
                    "Possessives (`DET` vs. `PRON` & `det:poss`)",
                    "Adnominal = `DET` (`Poss=Yes`), standalone = `PRON`; `det` or `det:poss`",
                    {
                        "ca": "`DET` (`Poss=Yes`, `Number[psor]`); PRON/DET marked TODO",
                        "es": "`DET` (`Poss=Yes`, `Number[psor]`)",
                        "fr": "`DET` (`Poss=Yes`, `Number[psor]`, `Person[psor]`)",
                        "gl": "`DET` (adnominal) vs. `PRON` (head)",
                        "it": "`DET` + `det:poss` (multiple `det` allowed)",
                        "pt": "`DET` / `PRON` (`det:predet` mentioned)",
                        "ro": "`DET` (`Position=Prenom|Postnom`, `Gender[psor]`, `Number[psor]`)",
                        "lij": "`DET` (adnominal possessives)",
                        "sc": "`DET` (adnominal) + `Poss=Yes`",
                        "scn": "`DET` + `det:poss` & `det:predet`",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Multiple determiners / predeterminers",
                    "`det` (optional `det:predet`)",
                    {
                        "it": "Allowed (`det:predet`, `det:poss`)",
                        "scn": "Allowed (`det:predet`, `det:poss`)",
                        "pt": "`det:predet` mentioned",
                        "sc": "Predeterminers (`totu`) tagged `DET`",
                        "frm": "Multiple `det()` allowed (`tout son ost`)",
                    },
                    default="Not discussed",
                ),
                make_row(
                    "`nmod` subtypes",
                    "Bare `nmod` (subtypes optional)",
                    {
                        "fr": "`nmod:appos`",
                        "it": "`nmod:lmod`",
                        "pt": "`nmod:spec`",
                        "ro": "`nmod:pmod`",
                    },
                    default="Bare `nmod` only",
                ),
                make_row(
                    "Proper names (`flat:name` vs. `flat`)",
                    "`flat` (or `flat:name`)",
                    {
                        "fr": "`flat:name`",
                        "gl": "`flat:name` (`TreeGal`/`PUD` only)",
                        "it": "`flat:name`",
                        "lij": "Bare `flat` (`dep/flat.md`)",
                    },
                    default="Bare `flat` / undocumented",
                ),
            ],
        },
        {
            "group": "Annotation guidelines",
            "slug": "07-simple-clauses",
            "ud_num": "2.2",
            "title": "Simple clauses",
            "ud_url": "https://universaldependencies.org/u/overview/simple-syntax.html",
            "heading_regexes": [r"^Core Arguments", r"^Word Order and Core Arguments$", r"^Non-verbal Clauses$", r"^Copula Constructions$", r"^auxiliaries verbs$"],
            "extra_files": [],
            "subpage_filters": [
                ("dep", lambda s, b: s in {
                    "nsubj", "nsubj-pass", "nsubj-outer", "obj", "iobj", "obl", "obl-arg", "obl-mod",
                    "obl-agent", "obl-pmod", "obl-tmod", "cop", "aux_", "aux-pass", "aux-tense", "expl",
                    "expl-pv", "expl-pass", "expl-impers", "expl-subj", "expl-poss", "expl-comp", "advmod-neg"
                }),
            ],
            "ud_general": (
                "Covers simple verbal and non-verbal clauses: core arguments (`nsubj`, `obj`, `iobj`) vs. obliques (`obl`), passive clauses (`nsubj:pass` + `aux:pass`), "
                "content-head non-verbal predicates (`cop` restricted to pure copulas), tense/aspect/mood auxiliaries (`aux`), expletives (`expl`), and negation (`advmod` + `Polarity=Neg`)."
            ),
            "default_rows": [
                make_row(
                    "Indirect objects (`iobj` vs. `obl:arg`)",
                    "`iobj` for bare core recipient; `obl` / `obl:arg` for prepositional recipient",
                    {
                        "ca": "No `iobj` -> `obl:arg` only",
                        "es": "No `iobj` -> `obl:arg` only (`iobj` only in English code-switching)",
                        "fr": "`iobj` for prepositionless pronouns only; PPs = `obl:arg`",
                        "it": "`iobj` for dative clitic pronouns only; PPs = `obl`",
                        "lij": "`iobj` for dative clitic pronouns only; PPs = `obl`",
                        "pt": "Broad `iobj` (incl. full NPs)",
                        "ro": "Broad `iobj` (incl. full NPs & +Anim double accusatives)",
                        "fro": "Broad `iobj` (incl. full NPs)",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Copula inventory (`cop`)",
                    "Pure copula (`ESSE`, plus `STARE` where stage-level copula)",
                    {
                        "ca": "`ser`, `estar` (pseudo-copulas excluded -> `xcomp`)",
                        "es": "`ser`, `estar` (pseudo-copulas excluded)",
                        "fr": "`être`",
                        "gl": "`ser`, `estar`",
                        "it": "`essere`",
                        "pt": "`ser`, `estar`",
                        "ro": "`fi`",
                        "lij": "`ëse`, `stâ`",
                        "oc": "`èsser`",
                        "sc": "`èssere`",
                        "scn": "`essiri`",
                        "pro": "`èser`/`esser`",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Modal verbs (`AUX` vs. `VERB`)",
                    "Language-specific; grammaticalized modals may be `AUX`",
                    {
                        "es": "`AUX` (`poder`, `deber`)",
                        "fr": "`VERB` (explicitly rejects modal `AUX`)",
                        "gl": "Periphrastic modals as `AUX` (`poderían`)",
                        "it": "`AUX` (`potere`, `dovere`, `volere`)",
                        "pt": "`AUX` (`poder`, `dever`, `continuar`)",
                        "ro": "Split: `VERB` in `RRT`, `AUX` (`putea`/`trebui`/`ști`) in `Nonstandard`",
                        "lij": "`AUX` (`dovei`, `poei`, `savei`, `voei`)",
                        "sc": "`AUX` (`pòdere`, `dèpere`, `chèrrere`)",
                        "scn": "`AUX` (`putiri`, `vuliri`, `sapiri`, `duviri`)",
                        "fro": "Semi-auxiliaries noted",
                        "pro": "Only `aver`/`èser` are `AUX`",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Tense/passive auxiliary subtypes",
                    "`aux` (tense) + `aux:pass` (passive)",
                    {
                        "fr": "`aux:tense`, `aux:pass`, `aux:caus`",
                        "ro": "Docs say stale `auxpass` (v2.19 treebanks use `aux:pass`)",
                        "gl": "`aux:pass` in `TreeGal`/`PUD` only (absent in `CTG`)",
                        "sc": "`èssere`/`àere` + conditional `dare`",
                    },
                    default="`aux` + `aux:pass`",
                ),
                make_row(
                    "Expletive / reflexive `SE` (`expl:*`)",
                    "`expl` (optional `expl:pv`, `expl:pass`, `expl:impers`)",
                    {
                        "ca": "`expl:pv`, `expl:pass`, `expl` (clitic doubling)",
                        "es": "`expl:pv`, `expl:pass`, `expl` (clitic doubling)",
                        "fr": "`expl:subj`, `expl:comp`, `expl:pass`, `expl:pv`",
                        "it": "`expl:pass`, `expl:impers` (`obj` for true refl)",
                        "pt": "`expl:pass` (docs), `expl:pv`/`impers` in data",
                        "ro": "`expl:pv`, `expl:pass`, `expl:impers`, `expl:poss`, bare `expl`",
                        "lij": "`expl:pv`, `expl:pass`, `expl:impers`",
                        "scn": "`expl:pv`, `expl:pass`, `expl:impers`",
                    },
                    default="Bare `expl` / undocumented",
                ),
                make_row(
                    "Negation syntax & POS",
                    "`advmod` + `Polarity=Neg` (or `PART`)",
                    {
                        "ca": "`no` = `PART` in docs (stale: `ADV` in v2.19 data), `Polarity=Neg`",
                        "es": "`no` = `PART` in docs (stale: `ADV` in v2.19 data), `Polarity=Neg`",
                        "fr": "`ne`/`pas`/`plus`/`jamais` = `ADV` (`ne`=`PART` in `ParTUT` only)",
                        "it": "`non` via `advmod:neg` subtype",
                        "pt": "`não`/`nem` = `PART`, `nunca`/`jamais` = `ADV`",
                        "ro": "`nu` = `PART`, `nici` = `ADV`; `Polarity=Neg` withheld from `PRON`/`DET`",
                        "fro": "Contracted `obj:advneg` subtype",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Differential Object Marking (DOM)",
                    "`obj` + `case` dependent on animated direct object",
                    {"es": "Documented (`a` + `obj`)", "ro": "Documented (`pe` + `obj`)"},
                    default="Undocumented",
                ),
            ],
        },
        {
            "group": "Annotation guidelines",
            "slug": "08-complex-clauses",
            "ud_num": "2.3",
            "title": "Complex clauses",
            "ud_url": "https://universaldependencies.org/u/overview/complex-syntax.html",
            "heading_regexes": [r"^Subordination$"],
            "extra_files": [],
            "subpage_filters": [
                ("dep", lambda s, b: s in {
                    "csubj", "csubj-pass", "csubj-relcl", "ccomp", "ccomp-pmod", "ccomp-relcl",
                    "ccomp-reported", "ccomp-speech", "xcomp", "advcl", "advcl-relcl", "advcl-pred",
                    "advcl-tcl", "acl", "acl-relcl", "acl-inf", "conj", "cc", "cc-nc", "mark", "mark-advmod", "parataxis"
                }),
            ],
            "ud_general": (
                "UD classifies subordinate clauses into clausal subjects (`csubj`), clausal complements (`ccomp` vs. obligatory-control `xcomp`), "
                "adverbial clauses (`advcl`), and adnominal clauses (`acl`, with `acl:relcl` for relative clauses), plus asymmetric left-headed coordination (`conj` + `cc`) and `parataxis`."
            ),
            "default_rows": [
                make_row(
                    "Relative clauses (`acl:relcl` & extensions)",
                    "`acl:relcl`",
                    {
                        "ca": "`acl:relcl` (prose, incl. article-headed relatives)",
                        "es": "`acl:relcl` (listed)",
                        "fr": "`acl:relcl` (`dep/acl-relcl.md`)",
                        "it": "`acl:relcl` + `advcl:relcl`, `ccomp:relcl`, `csubj:relcl`",
                        "lij": "`acl:relcl` + `advcl:relcl` (new in v2.19)",
                        "oc": "Copied `CorAG` page (modern `oc-TTB` has 0 `acl:relcl`)",
                        "pro": "`acl:relcl` (scoped to `CorAG`, also in `CronOc`)",
                        "pt": "`acl:relcl` (finite only) + `acl:inf`",
                        "scn": "`acl:relcl` (modeled on Italian)",
                        "fro": "`acl:relcl` (listed)",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Reported speech (`ccomp:*`)",
                    "`ccomp` (or `parataxis` for direct quotes)",
                    {
                        "it": "`ccomp:reported`",
                        "scn": "`ccomp:reported`",
                        "pt": "`ccomp:speech` (synonymous name collision!)",
                    },
                    default="Bare `ccomp` / undocumented",
                ),
                make_row(
                    "`xcomp` vs. `advcl` & clausal subtypes",
                    "`xcomp` (obligatory control) vs. `advcl` (adverbial)",
                    {
                        "it": "Adds `advcl:pred` for predicative adjuncts",
                        "ro": "Adds `advcl:tcl` & `ccomp:pmod`",
                        "pt": "Adds `acl:inf`",
                        "ca": "Dedicated `### Subordination` section",
                    },
                    default="Standard / undocumented",
                ),
                make_row(
                    "Coordination & `parataxis` subtypes",
                    "`conj`, `cc`, `parataxis`",
                    {
                        "fr": "`conj:reform`, `parataxis:insert`, `parataxis:parenth`",
                        "it": "`conj:reform`, `parataxis:appos/discourse/hashtag/insert/nsubj/obj/parenth/restart`",
                        "fro": "`cc:nc` (sentence-initial conjunction)",
                        "frm": "`cc:nc`",
                    },
                    default="Bare relations only",
                ),
            ],
        },
        {
            "group": "Annotation guidelines",
            "slug": "09-comparatives",
            "ud_num": "2.4",
            "title": "Comparative constructions",
            "ud_url": "https://universaldependencies.org/u/overview/comparatives.html",
            "heading_regexes": [r"comparative|superlative"],
            "extra_files": [("specific-syntax.md", r"Comparative|Superlative")],
            "subpage_filters": [
                ("dep", lambda s, b: s == "advcl-cmp"),
                ("feat", lambda s, b: s == "Degree"),
            ],
            "index_para_regex": r"comparative|superlative|advcl:cmp|Degree=Cmp",
            "embed_subpage_excerpts": True,
            "ud_general": (
                "UD has a dedicated guideline (`u/overview/comparatives.html`) analyzing comparative standards as `advcl` (or `obl`) dependents of the comparative "
                "adjective/adverb, with comparative markers (*than* / *que* / *che* / *di* / *decât*) attached via `mark` or `case`, and morphological degree marked via `Degree=Cmp|Sup|Abs`."
            ),
            "default_rows": [
                make_row(
                    "Syntactic trees for comparative clauses",
                    "Standard as `advcl` / `obl` under comparative adj/adv",
                    {
                        "fr": "Detailed in `specific-syntax.md` (`advcl`/`obl`, links UD general)",
                        "it": "Dedicated `dep/advcl-cmp.md` (`advcl:cmp` subtype)",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Morphological `Degree` feature",
                    "`Degree=Pos|Cmp|Sup|Abs`",
                    {
                        "ca": "`Pos`, `Cmp`, `Abs` (in `index.md`)",
                        "es": "`feat/Degree.md` (`Cmp`, `Abs`)",
                        "it": "`feat/Degree.md` (`Abs`, `Cmp`)",
                        "pt": "`feat/Degree.md`",
                        "lij": "`feat/Degree.md` (new in v2.19)",
                    },
                    default="Undocumented",
                ),
            ],
        },
        {
            "group": "Annotation guidelines",
            "slug": "10-other-constructions",
            "ud_num": "2.5",
            "title": "Other constructions",
            "ud_url": "https://universaldependencies.org/u/overview/specific-syntax.html",
            "heading_regexes": [r"^Specific constructions$"],
            "extra_files": ["specific-syntax.md"],
            "subpage_filters": [
                ("dep", lambda s, b: s in {
                    "advcl-cleft", "aux-caus", "nsubj-caus", "iobj-agent", "obj-agent", "obj-lvc",
                    "fixed", "flat-redup", "orphan", "discourse-enunc", "dislocated", "dislocated-subj",
                    "dislocated-obj", "dislocated-obl", "dislocated-mod", "vocative", "vocative-mention", "list"
                }),
            ],
            "ud_general": (
                "UD's `specific-syntax.html` covers cross-linguistic constructions not fitting basic clause templates: cleft sentences, causatives, "
                "ellipsis (`orphan`), multiword expressions (`fixed`, `flat`, `compound`), dislocation (`dislocated`), light-verb constructions (`obj:lvc`), "
                "interrogatives, lists (`list`), and vocatives."
            ),
            "default_rows": [
                make_row(
                    "Dedicated `specific-syntax.md` page",
                    "`u/overview/specific-syntax.html`",
                    {"fr": "Yes (`qu'est-ce que`, `est-ce que`, causatives, superlatives, comparatives, clefts)"},
                    default="No",
                ),
                make_row(
                    "Cleft & pseudo-cleft sentences",
                    "Copular cleft analysis",
                    {"fr": "Documented (`advcl:cleft` in `specific-syntax.md`)"},
                    default="Undocumented",
                ),
                make_row(
                    "Causative constructions",
                    "`VERB` (`faire`/`hacer`) + `xcomp`",
                    {"fr": "`aux:caus` + `nsubj:caus` + `iobj:agent`/`obj:agent`"},
                    default="Undocumented",
                ),
                make_row(
                    "Fixed MWEs (`fixed`)",
                    "Head-initial flat `fixed` for function MWEs",
                    {
                        "fr": "Dedicated `dep/fixed.md`",
                        "it": "Dedicated `dep/fixed.md`",
                        "pt": "Dedicated `dep/fixed.md`",
                        "lij": "Dedicated `dep/fixed.md` (new in v2.19)",
                    },
                    default="Undocumented (yet used in all 14 TBs!)",
                ),
                make_row(
                    "Dislocation (`dislocated`)",
                    "`dislocated` for topicalized/right-dislocated NPs",
                    {
                        "ca": "Explicitly unused",
                        "es": "Explicitly unused",
                        "fr": "Subtyped: `dislocated:subj/obj/obl/mod`",
                        "it": "Bare `dislocated`",
                        "pt": "Bare `dislocated`",
                        "ro": "Bare `dislocated`",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Enunciatives, reduplication & light verbs",
                    "Language-specific extensions",
                    {
                        "fr": "`obj:lvc` (light verbs)",
                        "it": "`flat:redup`, `vocative:mention`",
                        "oc": "`discourse:enunc` (Gascon)",
                        "pro": "`discourse:enunc` (Old Gascon)",
                        "ro": "`vocative:mention`",
                        "scn": "Reduplication flagged in `index.md`",
                    },
                    default="-",
                ),
            ],
        },
        # =====================================================================
        # GROUP III: DOCUMENTATION OF TAGS, FEATURES AND RELATIONS
        # =====================================================================
        {
            "group": "Documentation of tags, features and relations",
            "slug": "11-pos-tags",
            "ud_num": "3.1",
            "title": "POS tags",
            "ud_url": "https://universaldependencies.org/u/pos/index.html",
            "heading_regexes": [r"^Tags$"],
            "extra_files": [],
            "subpage_filters": [("pos", lambda s, b: True)],
            "ud_general": (
                "UD defines **17 Universal POS tags** (`u/pos/index.html`). Each language should document language-specific criteria for borderline tags, "
                "especially `AUX`, `PART`, `DET` vs. `PRON`, `ADJ` vs. `VERB` (participles), `SCONJ` vs. `ADP`/`PRON`, and `X`."
            ),
            "default_rows": [
                make_row(
                    "Dedicated `pos/*.md` page count",
                    "17 universal tags",
                    {
                        "ca": "5", "es": "16", "fr": "17", "gl": "0", "it": "17",
                        "pt": "16", "ro": "0", "lij": "2 (`DET`, `PART`)", "oc": "0",
                        "sc": "0", "scn": "0", "fro": "13", "frm": "0", "pro": "0",
                    },
                ),
                make_row(
                    "`PART` tag inventory (7-way split!)",
                    "Uninflected function particles not fitting other tags",
                    {
                        "ca": "`no` only (stale: `ADV` in v2.19 data)",
                        "es": "`no` only (stale: `ADV` in v2.19 data)",
                        "fr": "`ne` in `ParTUT` only (`ADV` elsewhere)",
                        "gl": "Only in `gl-CTG` (absent in `TreeGal`/`PUD`)",
                        "it": "English possessive `'s` only",
                        "pt": "Prefixes + predicative negators (`não`, `nem`)",
                        "ro": "Subjunctive `să` + negator `nu` + `ne-`",
                        "lij": "Euphonic `l'` before vowel-initial finite verbs",
                        "oc": "Gascon enunciative particles (`que`, `e`)",
                        "sc": "Reportative `nanca` only",
                        "scn": "Obligation particle `a` (`aviri a` + inf)",
                        "fro": "Unused / not listed",
                        "frm": "Explicitly unused",
                        "pro": "Old Gascon affirmative `que`",
                    },
                ),
                make_row(
                    "`AUX` lemma inventory",
                    "Copula + grammaticalized tense/aspect/mood/voice auxiliaries",
                    {
                        "ca": "`ser`, `estar`, `haver`",
                        "es": "`ser`, `estar`, `haber` + modals (`poder`, `deber`)",
                        "fr": "`être`, `avoir`, `faire`, `refaire`, `voir` (NO modals)",
                        "gl": "`ser`, `estar` + periphrastic/modals",
                        "it": "`essere`, `avere`, `venire`, `stare` + modals",
                        "pt": "`ser`, `estar`, `ter`, `ir` + modals (`poder`, `dever`, `continuar`)",
                        "ro": "`fi`, `avea`, `vrea` (+ `putea`/`trebui`/`ști` in `Nonstandard`)",
                        "lij": "`ëse`, `stâ`, `avei`, `vegnî`, `an(d)â` + 4 modals",
                        "oc": "`aver`, `èsser`",
                        "sc": "`èssere`, `àere`, `dare` (cond.) + 3 modals",
                        "scn": "`essiri`, `avíri`, `stari` + 4 modals",
                        "fro": "Generic UD definition only",
                        "frm": "Not enumerated",
                        "pro": "Strictly `aver`, `èser` only",
                    },
                ),
            ],
        },
        {
            "group": "Documentation of tags, features and relations",
            "slug": "12-features",
            "ud_num": "3.2",
            "title": "Features",
            "ud_url": "https://universaldependencies.org/u/feat/index.html",
            "heading_regexes": [r"^Features$", r"^Nominal Features$", r"^Verbal Features$", r"^Pronouns, Determiners, Quantifiers$", r"^Degree and Polarity$", r"^Polarity$", r"^Other Features$"],
            "extra_files": [],
            "subpage_filters": [("feat", lambda s, b: True)],
            "ud_general": (
                "UD defines a universal inventory of lexical and inflectional features (`u/feat/index.html`). Language-specific features are permitted "
                "when needed, but must be documented in `feat/*.md` and harmonized where languages share the same grammatical category."
            ),
            "default_rows": [
                make_row(
                    "Dedicated `feat/*.md` page count",
                    "27 universal features",
                    {
                        "ca": "0", "es": "21", "fr": "16", "gl": "1", "it": "15",
                        "pt": "7", "ro": "5", "lij": "2", "oc": "0",
                        "sc": "1", "scn": "1", "fro": "1", "frm": "0", "pro": "0",
                    },
                ),
                make_row(
                    "Clitic pronoun feature encoding (4-way split!)",
                    "No universal `Clitic` feature",
                    {
                        "ca": "`PrepCase=Npr|Pre` (in data)",
                        "es": "`PrepCase=Npr|Pre` (`feat/PrepCase.md`)",
                        "gl": "`Clitic=Yes` (`TreeGal`/`PUD` only)",
                        "it": "`Clitic=Yes`",
                        "ro": "`Strength=Weak|Strong` + `Variant=Short`",
                        "sc": "`Clitic=Yes` (`feat/Clitic.md`)",
                        "scn": "`Clitic=Yes` (blank page, used in data)",
                    },
                    default="Unmarked",
                ),
                make_row(
                    "Language-specific (non-universal) features",
                    "Permitted when documented",
                    {
                        "es": "`NumForm`, `PrepCase`, `PunctSide`, `PunctType`",
                        "fr": "`Emph`",
                        "gl": "`Clitic`",
                        "it": "`Clitic`",
                        "ro": "`Compound`, `PartType`, `Position`, `Strength`, `Variant`",
                        "lij": "`Style` (new in v2.19)",
                        "sc": "`Clitic`",
                        "scn": "`Clitic`",
                        "fro": "`Morph=VFin/VInf/VPar`",
                    },
                    default="None documented",
                ),
                make_row(
                    "`Aspect` & `Voice` features",
                    "Universal verbal features",
                    {
                        "ca": "Explicitly omitted",
                        "es": "Explicitly omitted",
                        "fr": "`Voice` omitted; `Tense=Imp` used",
                        "it": "`Tense=Imp` used",
                        "ro": "`Aspect` omitted; `Voice` / `Tense` used",
                    },
                    default="Varies / undocumented",
                ),
                make_row(
                    "`Polite` (T/V address) feature",
                    "`Polite=Form|Infm`",
                    {"ca": "Documented (`vostè`/`tu`)", "es": "Documented (`usted`/`tú`)", "ro": "Used in data"},
                    default="Undocumented",
                ),
            ],
        },
        {
            "group": "Documentation of tags, features and relations",
            "slug": "13-layered-features",
            "ud_num": "3.3",
            "title": "Layered features",
            "ud_url": "https://universaldependencies.org/u/overview/feat-layers.html",
            "heading_regexes": [r"layer"],
            "extra_files": [],
            "subpage_filters": [("feat", lambda s, b: "-psor" in s or "psor" in s or bool(re.search(r"\[psor\]|\[lex\]|\[cxtx\]|\[denom\]", b)))],
            "index_para_regex": r"feat-layers|\[psor\]|\[lex\]|\[cxtx\]|\[denom\]|layered feature",
            "embed_subpage_excerpts": True,
            "ud_general": (
                "Layered features (`Feature[layer]=Value`, `u/overview/feat-layers.html`) allow a single token to carry two values of the same feature — "
                "most commonly possessor vs. possessee agreement (`Number[psor]`, `Gender[psor]`, `Person[psor]`) on possessive determiners/pronouns."
            ),
            "default_rows": [
                make_row(
                    "Possessor layers (`[psor]`)",
                    "`Number[psor]`, `Gender[psor]`, `Person[psor]`",
                    {
                        "ca": "`Number[psor]`",
                        "es": "`Number[psor]` (`feat/Number-psor.md`)",
                        "fr": "`Number[psor]`, `Person[psor]` (dedicated pages)",
                        "ro": "`Number[psor]`, `Gender[psor]`",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Lexical vs. contextual layers (`[lex]`/`[cxtx]`/`[denom]`)",
                    "Not part of universal UD layer set",
                    {"fr": "`Gender[lex]`, `Number[lex]`, `Gender[cxtx]`, `Number[cxtx]`, `Tense[denom]` (SUD-derived TBs since v2.17)"},
                    default="Not used",
                ),
            ],
        },
        {
            "group": "Documentation of tags, features and relations",
            "slug": "14-syntactic-relations",
            "ud_num": "3.4",
            "title": "Syntactic relations",
            "ud_url": "https://universaldependencies.org/u/dep/index.html",
            "heading_regexes": [r"^Relations Overview$", r"^Relation Subtypes$"],
            "extra_files": [],
            "subpage_filters": [("dep", lambda s, b: True)],
            "ud_general": (
                "UD defines **37 universal dependency relations** (`u/dep/index.html`) plus colon-delimited language-specific subtypes (`rel:subtype`), "
                "which should be documented in `dep/*.md` and tabulated in `dep-index.md` / `Relations Overview`."
            ),
            "default_rows": [
                make_row(
                    "Total `dep/*.md` pages (of which subtypes)",
                    "37 universal relations",
                    {
                        "ca": "0 (0)", "es": "27 (4)", "fr": "65 (28)", "gl": "0 (0)", "it": "71 (29)",
                        "pt": "44 (6)", "ro": "33 (8)", "lij": "17 (12)", "oc": "3 (3)",
                        "sc": "0 (0)", "scn": "5 (5)", "fro": "34 (11)", "frm": "4 (4)", "pro": "3 (3)",
                    },
                ),
                make_row(
                    "Explicitly unused universal relations",
                    "Document unused universal labels",
                    {
                        "ca": "`clf`, `dislocated`, `iobj`",
                        "es": "`clf`, `dislocated`, `iobj`",
                        "fr": "`clf`, `list`",
                    },
                    default="Not listed",
                ),
                make_row(
                    "Synonymous subtype collisions",
                    "Harmonized subtype naming encouraged",
                    {
                        "ca": "`obl:arg`",
                        "es": "`obl:arg`",
                        "fr": "`obl:arg`",
                        "it": "`ccomp:reported`",
                        "pt": "`ccomp:speech`",
                        "ro": "`obl:pmod`, `nmod:pmod`, `ccomp:pmod`",
                        "lij": "`obl:arg`",
                        "scn": "`ccomp:reported`",
                    },
                    default="-",
                ),
                make_row(
                    "Stale UD v1 relation labels in docs",
                    "Deprecated in UD v2",
                    {
                        "it": "`dobj`, `nsubjpass` in prose",
                        "pt": "`auxpass`, `dobj`, `nsubjpass`, `csubjpass` in prose",
                        "ro": "`auxpass` (called 'exception'), `dobj` in prose",
                    },
                    default="Clean",
                ),
            ],
        },
        {
            "group": "Documentation of tags, features and relations",
            "slug": "15-misc-attributes",
            "ud_num": "3.5",
            "title": "MISC attributes",
            "ud_url": "https://universaldependencies.org/misc.html",
            "heading_regexes": [r"MISC|Multiword expressions"],
            "extra_files": [],
            "subpage_filters": [("feat", lambda s, b: s in {"ExtPos", "Style"})],
            "index_para_regex": r"\bMISC\b|SpaceAfter|MWEPOS|ExtPos|ExtUPOS|Gloss=",
            "embed_subpage_excerpts": True,
            "ud_general": (
                "The 10th CoNLL-U column (`MISC`) stores token-level annotations outside core morphosyntax: `SpaceAfter=No`, `Gloss=...`, `Translit=...`, "
                "`CorrectForm=...`, `Lang=...`, coreference/entity markup, and (historically) `ExtPos` (now promoted to `FEATS`)."
            ),
            "default_rows": [
                make_row(
                    "`ExtPos` / `MWEPOS` documented",
                    "`ExtPos` promoted to `FEATS`",
                    {
                        "fr": "`feat/ExtPos.md`",
                        "it": "`feat/ExtPos.md`",
                        "pt": "`MWEPOS` in `index.md` + `feat/ExtPos.md`",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Spoken / Coref / Variation `MISC` attributes",
                    "Standard `MISC` keys (`Lang`, `CorrectForm`, `Entity`)",
                    {
                        "ca": "CorefUD entities in `ca-AnCora` (README only)",
                        "es": "CorefUD entities in `es-AnCora` (README only)",
                        "it": "`Lang`, `Variety`, `Nonce`, `ExtUPOS`, `ExtLemma` in `KIParlaForest` README",
                        "lij": "Style/MISC notes in v2.19 pages",
                    },
                    default="Undocumented",
                ),
            ],
        },
        {
            "group": "Documentation of tags, features and relations",
            "slug": "16-foreign-expressions",
            "ud_num": "3.6",
            "title": "Foreign expressions and code-switching",
            "ud_url": "https://universaldependencies.org/foreign.html",
            "heading_regexes": [r"foreign|code-?switch"],
            "extra_files": [],
            "subpage_filters": [
                ("feat", lambda s, b: s == "Foreign"),
                ("dep", lambda s, b: s == "flat-foreign"),
                ("pos", lambda s, b: s == "X"),
            ],
            "index_para_regex": r"\bForeign\b|flat:foreign|code-?switch|foreign\.html|English",
            "embed_subpage_excerpts": True,
            "ud_general": (
                "UD recommends tagging unassimilated multi-word foreign phrases as `X` with `Foreign=Yes` linked via `flat:foreign`, while embedded "
                "code-switched clauses with full internal syntax retain their native POS/relations and mark language switches (`Lang=...` in `MISC`)."
            ),
            "default_rows": [
                make_row(
                    "`Foreign=Yes` feature page",
                    "`Foreign=Yes` on foreign tokens",
                    {"es": "Yes (`feat/Foreign.md`)", "it": "Yes (`feat/Foreign.md`)"},
                    default="No `feat/Foreign.md`",
                ),
                make_row(
                    "`flat:foreign` relation documented",
                    "`flat:foreign` for multi-word foreign phrases",
                    {
                        "fr": "Yes (`dep/flat-foreign.md`)",
                        "gl": "Mentioned (`TreeGal`/`PUD` only)",
                        "it": "Yes (`dep/flat-foreign.md`)",
                        "lij": "Under `dep/flat.md`",
                    },
                    default="Undocumented",
                ),
                make_row(
                    "Code-switching edge cases documented",
                    "Keep native syntax + mark language switch",
                    {
                        "es": "`iobj` allowed only in English code-switching",
                        "it": "`PART` restricted to English possessive `'s`",
                    },
                    default="Not discussed",
                ),
            ],
        },
    ]


def ensure_editable_texts_file(spec, matches, inv, reset=False):
    """
    Create docs/ud-structure/texts/<slug>.md if missing (or --reset-texts).
    Never overwrites existing manual edits / @NoteAuthor: annotations by default.
    """
    os.makedirs(TEXTS_DIR, exist_ok=True)
    path = os.path.join(TEXTS_DIR, f"{spec['slug']}.md")
    if os.path.exists(path) and not reset:
        return path

    lines = [
        f"<!-- Editable language-specific documentation texts for: {spec['ud_num']}. {spec['title']} -->",
        "<!-- Add inline notes anywhere on their own line using: @NoteYourName: your comment -->",
        "<!-- Example: @NoteLudovica: this section is useless because it's not language-specific -->",
        "",
    ]
    any_lang = False
    for code, name, _ in CURATED_LANGS:
        m = matches[code]
        if not m["excerpts"] and not m["subpages"]:
            continue
        any_lang = True
        lines.append(f"## {name} (`{code}`)")
        lines.append("")
        for src_label, raw_txt in m["excerpts"]:
            cleaned = bd.transform_ud_markdown(raw_txt, code, "", inv)
            # Demote internal headings so ## is strictly reserved for language separators
            cleaned = re.sub(
                r"^#{1,4}\s+(.+)$",
                lambda hm: f"**{hm.group(1).strip()}**",
                cleaned,
                flags=re.M,
            )
            lines.append(f"**Source: {src_label}** ([open full {name} docs](/languages/{code}/))")
            lines.append("")
            lines.append(cleaned.strip())
            lines.append("")
        if m["subpages"]:
            by_cat = {}
            for cat, slug in m["subpages"]:
                by_cat.setdefault(cat, []).append(slug)
            for cat, slugs in by_cat.items():
                sub_links = ", ".join(
                    f"[`{s.rstrip('_').replace('-', ':')}`](/languages/{code}/{cat}/{s})"
                    for s in slugs
                )
                lines.append(f"**Dedicated `{cat}/` pages ({len(slugs)})**: {sub_links}")
                lines.append("")

    if not any_lang:
        lines.append("_No Romance language currently documents this UD section._\n")

    open(path, "w", encoding="utf8").write("\n".join(lines).rstrip() + "\n")
    return path


GITHUB_BLOB = "https://github.com/ellepannitto/romance-annotation/blob/main"
GITHUB_TREE = "https://github.com/ellepannitto/romance-annotation/tree/main"


def render_notes_in_markdown(md_text):
    """
    Transform lines starting with `@Note<Author>: <text>` into styled HTML callout divs.
    Returns (transformed_markdown, note_count).
    """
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
                body = format_cell_inline_code(m.group(2).strip())
                out.append(
                    f'<div class="ud-author-note{cls}"><span class="ud-note-tag">{html_lib.escape(tag)}</span> {body}</div>'
                )
                count += 1
                continue
        out.append(line)
    return "\n".join(out), count


def render_expandable_texts_section(spec, texts_path):
    """Read editable texts/<slug>.md, render @NoteAuthor: callouts, and wrap in expandable <details>."""
    raw = open(texts_path, encoding="utf8").read()
    # Strip top HTML comments
    raw_no_comments = re.sub(r"^<!--[\s\S]*?-->\s*", "", raw, flags=re.M).strip()

    # Split into intro (optional top-level notes) + per-language ## sections
    parts = re.split(r"(?m)^(?=##\s+)", raw_no_comments)
    top_intro = ""
    lang_blocks = []
    total_notes = 0

    for part in parts:
        part = part.strip()
        if not part:
            continue
        if part.startswith("## "):
            first_nl = part.find("\n")
            heading = part[3:first_nl].strip() if first_nl != -1 else part[3:].strip()
            body = part[first_nl + 1 :].strip() if first_nl != -1 else ""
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
    rel_texts = f"ud-structure/texts/{spec['slug']}.md"

    out = [
        "## 3. Language-Specific Texts Compared",
        "",
        f"Editable source on GitHub: [`docs/{rel_texts}`]({GITHUB_BLOB}/docs/{rel_texts}) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).",
        "",
    ]
    if top_intro:
        out += [top_intro, ""]

    out.append('<details class="ud-texts-box">')
    out.append(
        f"<summary>Expand all language-specific texts ({len(lang_blocks)} language{'s' if len(lang_blocks) != 1 else ''}{note_badge})</summary>"
    )
    out.append("")

    if not lang_blocks:
        out.append("_No language-specific text entries._")
        out.append("")
    else:
        for heading, rendered_body, n_notes, wc in lang_blocks:
            pill = (
                f' <span class="ud-note-tag">{n_notes} note{"s" if n_notes != 1 else ""}</span>'
                if n_notes
                else ""
            )
            # Clean backticks in summary heading for crisp HTML
            heading_html = re.sub(r"`([^`]+)`", r"<code>\1</code>", html_lib.escape(heading))
            out.append("<details>")
            out.append(f"<summary><strong>{heading_html}</strong> — {wc:,} words{pill}</summary>")
            out.append("")
            out.append(rendered_body)
            out.append("")
            out.append("</details>")
            out.append("")

    out.append("</details>")
    out.append("")
    return "\n".join(out)


def ensure_editable_table_csv(spec, reset=False):
    """
    Create docs/ud-structure/tables/<slug>.csv if missing (or --reset-tables).
    Columns: item, notes, UD, ca, es, fr, gl, it, pt, ro, lij, oc, sc, scn, fro, frm, pro.
    Never overwrites manual edits by default.
    """
    os.makedirs(TABLES_DIR, exist_ok=True)
    path = os.path.join(TABLES_DIR, f"{spec['slug']}.csv")
    if os.path.exists(path) and not reset:
        return path

    with open(path, "w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLS)
        w.writeheader()
        for r in spec.get("default_rows", []):
            w.writerow(r)
    return path


def format_cell_inline_code(text):
    """Escape HTML and format `code`, **bold**, and Markdown links inside notes & matrix cells."""
    escaped = html_lib.escape((text or "").strip())
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(
        r"\[([^\]]+)\]\((https?://[^)]+)\)",
        r'<a href="\2" target="_blank" rel="noopener">\1</a>',
        escaped,
    )
    escaped = re.sub(r"\[([^\]]+)\]\((/[^)]+)\)", r'<a href="#\2">\1</a>', escaped)
    return escaped


def render_comparison_matrix_section(spec, csv_path):
    """Render Section 4 directly from docs/ud-structure/tables/<slug>.csv."""
    with open(csv_path, encoding="utf8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or CSV_COLS
        rows = list(reader)

    col_keys = [c for c in fieldnames if c not in ("item", "notes")]
    rel_csv = f"data/ud-structure/{spec['slug']}.csv"

    esc = html_lib.escape
    html_parts = [
        '<div class="ud-stats-wrap">',
        '<table class="ud-stats-table ud-matrix-table">',
        "<thead>",
        '<tr class="lang-row">',
        '<th class="col-feat">Item</th>',
        '<th class="col-notes">Notes</th>',
    ]
    for idx, col in enumerate(col_keys):
        if col == "UD":
            html_parts.append('<th class="lang-ud lang-sep">UD General</th>')
        else:
            lname = LANG_NAMES.get(col, col)
            sep_cls = " lang-sep" if idx == 1 else ""
            html_parts.append(
                f'<th class="lang-{esc(col)}{sep_cls}">{esc(lname)} (<code>{esc(col)}</code>)</th>'
            )
    html_parts.append("</tr>")
    html_parts.append("</thead>")
    html_parts.append("<tbody>")

    for r in rows:
        item_txt = (r.get("item") or "").strip()
        if not item_txt:
            continue
        notes_txt = (r.get("notes") or "").strip()
        html_parts.append("<tr>")
        html_parts.append(f'<td class="col-feat">{format_cell_inline_code(item_txt)}</td>')
        html_parts.append(f'<td class="col-notes">{format_cell_inline_code(notes_txt)}</td>')
        for idx, col in enumerate(col_keys):
            val = r.get(col, "")
            if col == "UD":
                html_parts.append(f'<td class="lang-ud lang-sep">{format_cell_inline_code(val)}</td>')
            else:
                sep_cls = " lang-sep" if idx == 1 else ""
                html_parts.append(f'<td class="lang-{esc(col)}{sep_cls}">{format_cell_inline_code(val)}</td>')
        html_parts.append("</tr>")

    html_parts.append("</tbody>")
    html_parts.append("</table>")
    html_parts.append("</div>")

    return (
        "## 4. Cross-Language & UD General Comparison Matrix\n\n"
        f"Editable CSV source on GitHub: [`{rel_csv}`]({GITHUB_BLOB}/{rel_csv}) — **rows = comparison items** (add/remove rows or edit `notes`), "
        "**columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.\n\n"
        + "\n".join(html_parts)
        + "\n"
    )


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

SECTION_GREW_MAP = {
    "01-tokenization": ["q16-foreign-and-typos", "q18-regional-and-historical-extensions"],
    "02-morphology": ["q10-participles-and-gerunds", "q03-clitic-features", "q09-layered-features"],
    "03-syntax": ["q15-mwe-and-divergent-relations", "q14-xcomp-vs-advcl"],
    "05-typos": ["q16-foreign-and-typos"],
    "06-nominals": ["q08-possessives-det", "q17-dom-and-nominal-case"],
    "07-simple-clauses": [
        "q02-iobj-vs-obl-arg",
        "q04-aux-and-modals",
        "q05-copula-constructions",
        "q06-negation-polarity",
        "q07-expletives-se",
    ],
    "08-complex-clauses": ["q11-relative-clauses", "q14-xcomp-vs-advcl"],
    "09-comparatives": ["q12-comparatives-and-degree"],
    "10-other-constructions": ["q13-clefts-and-reported-speech"],
    "11-pos-tags": ["q01-part-tag", "q10-participles-and-gerunds"],
    "12-features": [
        "q03-clitic-features",
        "q06-negation-polarity",
        "q08-possessives-det",
        "q12-comparatives-and-degree",
        "q17-dom-and-nominal-case",
        "q18-regional-and-historical-extensions",
    ],
    "13-layered-features": ["q09-layered-features"],
    "14-syntactic-relations": [
        "q15-mwe-and-divergent-relations",
        "q02-iobj-vs-obl-arg",
        "q04-aux-and-modals",
        "q07-expletives-se",
        "q18-regional-and-historical-extensions",
    ],
    "16-foreign-expressions": ["q16-foreign-and-typos"],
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

PRIMARY_SECTION_GREW = {}
for _qs, (_sec, _lbl) in GREW_QUERY_PRIMARY.items():
    PRIMARY_SECTION_GREW.setdefault(_sec, []).append(_qs)


def render_grew_link_box(section_slug):
    qslugs = SECTION_GREW_MAP.get(section_slug, [])
    if not qslugs:
        return ""
    esc = html_lib.escape
    items = []
    for qs in qslugs:
        primary_sec, primary_label = GREW_QUERY_PRIMARY[qs]
        href = f"#/ud-structure/{esc(primary_sec)}?id={esc(qs)}"
        if primary_sec == section_slug:
            suffix = " <em>(embedded below in §5)</em>"
        else:
            suffix = f" <em>(in {esc(primary_label)})</em>"
        items.append(f'<li><a href="{href}">{esc(GREW_QUERY_META[qs])}</a>{suffix}</li>')
    return (
        '\n\n<div class="grew-link-box">'
        '<div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>'
        "Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section:"
        f'<ul>{"".join(items)}</ul>'
        "</div>\n"
    )


def render_embedded_grew_section(section_slug):
    primary_qslugs = PRIMARY_SECTION_GREW.get(section_slug, [])
    secondary_qslugs = [
        qs for qs in SECTION_GREW_MAP.get(section_slug, []) if qs not in primary_qslugs
    ]
    if not primary_qslugs:
        return ""

    parts = [
        "## 5. Grew Query Results (51 Curated Treebanks, UD v2.19)",
        "",
        "Expand any query suite below to inspect copyable Grew patterns, `universal.grew.fr` links, "
        "14-language summaries, editable 51-treebank tables, and matched example sentences.",
        "",
    ]

    for qs in primary_qslugs:
        frag_path = os.path.join(GREW_FRAGMENTS_DIR, f"{qs}.md")
        if os.path.exists(frag_path):
            parts.append(open(frag_path, encoding="utf8").read().strip())
            parts.append("")
        else:
            parts.append(
                f"> *Grew query fragment `{qs}` not yet generated — run `python3 scripts/run_grew_queries.py` then `python3 scripts/build_ud_structure.py`.*"
            )
            parts.append("")

    if secondary_qslugs:
        parts.append("### Related Grew Queries in Other UD Sections")
        parts.append("")
        for qs in secondary_qslugs:
            primary_sec, primary_label = GREW_QUERY_PRIMARY[qs]
            parts.append(
                f"- [**{GREW_QUERY_META[qs]}**](/ud-structure/{primary_sec}?id={qs}) *(in {primary_label})*"
            )
        parts.append("")

    return "\n".join(parts)


def render_page(spec, all_data, inv, reset_texts=False, reset_tables=False):
    matches = {code: match_spec(all_data[code], spec) for code, _, _ in CURATED_LANGS}
    explicit = [c for c, _, _ in CURATED_LANGS if matches[c]["excerpts"] or matches[c]["subpages"]]
    silent = [c for c, _, _ in CURATED_LANGS if c not in explicit]

    # Ensure editable source files exist (never overwriting existing manual edits unless forced)
    texts_path = ensure_editable_texts_file(spec, matches, inv, reset=reset_texts)
    csv_path = ensure_editable_table_csv(spec, reset=reset_tables)

    recap_links = {
        "11-pos-tags": "[Page-by-Page POS Recap (17 tags) →](/ud-structure/recap/pos)",
        "12-features": "[Page-by-Page Features Recap (33 features) →](/ud-structure/recap/feat)",
        "14-syntactic-relations": "[Page-by-Page Relations & Subtypes Recap (108 pages) →](/ud-structure/recap/dep)",
    }
    recap_banner = (
        f"\n> **Specific pages comparison:** {recap_links[spec['slug']]}\n"
        if spec["slug"] in recap_links
        else ""
    )
    audit_path = os.path.join(UD_STRUCT_DIR, "audits", f"{spec['slug']}.md")
    mwt_plan_path = os.path.join(UD_STRUCT_DIR, "audits", f"{spec['slug']}-mwt-plan.md")
    mwt_plan_suffix = (
        f" · [MWT Action Plan & Literature →](/ud-structure/audits/{spec['slug']}-mwt-plan)"
        if os.path.exists(mwt_plan_path)
        else ""
    )
    audit_banner = (
        f"\n> **Empirical 51-treebank audit & issue draft:** [Open {spec['ud_num']} {spec['title']} Empirical Audit →](/ud-structure/audits/{spec['slug']}){mwt_plan_suffix}\n"
        if os.path.exists(audit_path)
        else ""
    )
    grew_box = render_grew_link_box(spec["slug"])

    lines = [
        f"# {spec['ud_num']}. {spec['title']}",
        "",
        f"[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** {spec['group']} · [UD General Guideline ↗]({spec['ud_url']})" + recap_banner + audit_banner + grew_box,
        "",
        "## 1. UD General Reference",
        "",
        f"> {spec['ud_general']}",
        "",
        f"Official UD page: [{spec['ud_url']}]({spec['ud_url']})",
        "",
        "## 2. Which Romance Languages Specify This Section?",
        "",
        f"**Documented in {len(explicit)}/14 curated varieties** · "
        + (f"Silent in: {', '.join(f'`{c}`' for c in silent)}" if silent else "Covered by all 14 curated varieties."),
        "",
        "| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |",
        "|---|---|---|---|---|---|---:|---|",
    ]

    for code, name, tier in CURATED_LANGS:
        m = matches[code]
        h_str = ", ".join(f"`{h}`" for h in m["headings"]) if m["headings"] else "—"
        e_str = ", ".join(f"[`{ef}`](/languages/{code}/{ef[:-3]})" for ef in m["extra_files"]) if m["extra_files"] else "—"
        if m["subpages"]:
            by_cat = {}
            for cat, slug in m["subpages"]:
                by_cat.setdefault(cat, []).append(slug)
            sub_str = ", ".join(f"[{len(sl)} `{cat}/`](/languages/{code}/{cat}/)" for cat, sl in by_cat.items())
        else:
            sub_str = "—"
        icon = "✓" if (m["excerpts"] or m["subpages"]) else "-"
        lines.append(
            f"| {icon} **{name}** | `{code}` | {tier} | {h_str} | {e_str} | {sub_str} | {m['words']:,} | [Docs](/languages/{code}/) |"
        )

    lines += [
        "",
        render_expandable_texts_section(spec, texts_path),
        render_comparison_matrix_section(spec, csv_path),
    ]
    grew_section = render_embedded_grew_section(spec["slug"])
    if grew_section:
        lines += ["", grew_section]

    return "\n".join(lines), matches


def main():
    args = set(sys.argv[1:])
    reset_texts = "--reset-texts" in args
    reset_tables = "--reset-tables" in args

    os.makedirs(UD_STRUCT_DIR, exist_ok=True)
    os.makedirs(TEXTS_DIR, exist_ok=True)
    os.makedirs(TABLES_DIR, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)

    inv = bd.collect_inventory()
    all_data = load_all_language_docs()
    specs = make_specs()

    # Remove stale top-level .md pages in docs/ud-structure/ only if not in specs (never touches texts/ or tables/)
    valid_md = {f"{s['slug']}.md" for s in specs} | {"README.md"}
    for fn in os.listdir(UD_STRUCT_DIR):
        full = os.path.join(UD_STRUCT_DIR, fn)
        if os.path.isfile(full) and fn.endswith(".md") and fn not in valid_md:
            os.remove(full)

    csv_rows = []
    group_tables = {}

    for spec in specs:
        page_md, matches = render_page(spec, all_data, inv, reset_texts=reset_texts, reset_tables=reset_tables)
        open(os.path.join(UD_STRUCT_DIR, f"{spec['slug']}.md"), "w", encoding="utf8").write(page_md)

        marks = []
        covered = 0
        csv_row = {
            "ud_group": spec["group"],
            "ud_section": f"{spec['ud_num']}. {spec['title']}",
            "ud_url": spec["ud_url"],
            "slug": spec["slug"],
        }
        for code, _, _ in CURATED_LANGS:
            m = matches[code]
            if m["excerpts"] or m["subpages"]:
                mark, st = "✓", "YES"
                covered += 1
            else:
                mark, st = "-", "NO"
            marks.append(mark)
            csv_row[code] = st
        csv_row["covered_count"] = covered
        csv_rows.append(csv_row)

        row_md = (
            f"| [**{spec['title']}**](/ud-structure/{spec['slug']}) ([UD ↗]({spec['ud_url']})) | "
            + " | ".join(marks)
            + f" | **{covered}/14** |"
        )
        group_tables.setdefault(spec["group"], []).append(row_md)

    # Write coverage matrix CSV
    csv_path = os.path.join(OUT_DIR, "ud_structure_coverage.csv")
    fieldnames = ["ud_group", "ud_section", "ud_url", "slug", "covered_count"] + LANG_CODES
    with open(csv_path, "w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(csv_rows)

    # Write docs/ud-structure/README.md
    lang_hdr = " | ".join(f"[`{c}`](/languages/{c}/)" for c, _, _ in CURATED_LANGS)
    align = "|".join(":---:" for _ in CURATED_LANGS)

    idx = [
        "# UD Guidelines Structure — Cross-Romance Comparison",
        "",
        "Mirrors the exact official **UD Guidelines** table of contents ([universaldependencies.org/guidelines.html](https://universaldependencies.org/guidelines.html)), showing for **every UD section** which of the **14 curated Romance varieties** (synced to UD v2.19) document it.",
        "",
        "Each section page contains:",
        "1. **UD General Reference**",
        "2. **Language Coverage Table** (`✓` / `-`)",
        "3. **Expandable Language-Specific Texts Compared** — sourced from editable `docs/ud-structure/texts/<slug>.md` files supporting inline `@NoteYourName: ...` annotations",
        f"4. **Cross-Language & UD General Comparison Matrix** — sourced from editable [`data/ud-structure/`]({GITHUB_TREE}/data/ud-structure) CSV files (items on rows, `UD` + 14 languages on color-coded columns + `notes`)",
        f"5. **Embedded Grew Query Results (51 Curated Treebanks, UD v2.19)** — collapsible empirical corpus checks (Grew patterns, `universal.grew.fr` links, language summaries, editable [`data/grew-results/`]({GITHUB_TREE}/data/grew-results) 51-treebank tables, and matched sentences) embedded directly in each primary UD section",
        "",
        "Legend: `✓` = documented · `-` = undocumented.",
        "",
    ]

    for group_name in (
        "Basic principles",
        "Annotation guidelines",
        "Documentation of tags, features and relations",
    ):
        idx += [
            f"## {group_name}",
            "",
            f"| UD Guidelines Section | {lang_hdr} | Coverage |",
            f"|---|{align}|---:|",
        ] + group_tables[group_name] + [""]

    idx += [
        "## Page-by-Page Recap of Specific UD Pages (`pos/`, `feat/`, `dep/`)",
        "",
        "Compare individual language-specific pages side-by-side (e.g., `det:poss`, `iobj`, `Clitic`, `AUX`, `acl:relcl`) across all languages that document them:",
        "- [**All Specific Pages Recap Overview**](/ud-structure/recap/)",
        "- [**POS Tags Recap (17 pages)**](/ud-structure/recap/pos) · [**Features Recap (33 pages)**](/ud-structure/recap/feat) · [**Syntactic Relations & Subtypes Recap (108 pages)**](/ud-structure/recap/dep)",
        "",
        "## Universal / Format-Only UD Pages (Non-Language-Specific)",
        "",
        "These items from [guidelines.html](https://universaldependencies.org/guidelines.html) are universal technical specifications rather than language-specific guidelines:",
        "- [CoNLL-U format](https://universaldependencies.org/format.html) & [extensions](https://universaldependencies.org/ext-format.html)",
        "- [Conversion from other tagsets](https://universaldependencies.org/tagset-conversion/index.html)",
        "- [Guidelines change history](https://universaldependencies.org/changes.html) & [Incubator for Construction-Oriented Documentation](https://universaldependencies.org/workgroups/newdoc/index.html)",
        "- Auto-generated data surveys: [Enhanced in data](https://universaldependencies.org/survey-enhanced.html), [Features in data](https://universaldependencies.org/survey-feats.html), [Relations in data](https://universaldependencies.org/survey-deprel.html), [MISC in data](https://universaldependencies.org/survey-misc.html)",
        "",
        f"*(Machine-readable coverage matrix on GitHub: [`data/ud-structure/ud_structure_coverage.csv`]({GITHUB_BLOB}/data/ud-structure/ud_structure_coverage.csv))*",
        "",
    ]

    open(os.path.join(UD_STRUCT_DIR, "README.md"), "w", encoding="utf8").write("\n".join(idx))
    print(f"Rendered docs/ud-structure/README.md + {len(specs)} pages from editable texts/*.md & tables/*.csv.")


if __name__ == "__main__":
    main()
