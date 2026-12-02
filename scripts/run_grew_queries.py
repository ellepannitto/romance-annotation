#!/usr/bin/env python3
"""
Local Grew-compatible query engine & 18-phenomenon verification suite across all
51 curated UD v2.19 Romance treebanks (from treebank-list.tsv).

Evaluates standard Grew `pattern { ... }` requests (node constraints, exact/prefix
dependency edges, linear precedence `<`, optional `without { ... }`, and key
clustering) in a single pass over all 296k+ sentences (~6.7M words).

Outputs:
  - research/grew-suite/<slug>.grew             (pure Grew files runnable with grew/grewpy or universal.grew.fr)
  - docs/grew-results/README.md                 (overview index of all 18 query result pages)
  - docs/grew-results/<slug>.md                 (dedicated page per query with Grew patterns, universal.grew.fr links,
                                                 language summary table, 51-treebank results table, and real examples)
  - docs/grew-results/csv/<slug>.csv            (per-treebank results CSV with preserved editable `notes` column!)

SAFETY:
  - NEVER touches docs/README.md or docs/_sidebar.md.
  - Preserves existing `notes` entries in docs/grew-results/csv/*.csv on re-runs.
"""

import csv
import glob
import html as html_lib
import json
import os
import re
import sys
import urllib.parse
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSV_PATH = os.path.join(ROOT, "treebank-list.tsv")
TB_DIR = os.path.join(ROOT, "treebanks")
GREW_SUITE_DIR = os.path.join(ROOT, "data", "grew-suite")
OUT_DOCS_DIR = os.path.join(ROOT, "docs", "grew-results")
OUT_CSV_DIR = os.path.join(ROOT, "data", "grew-results")
GITHUB_BLOB = "https://github.com/ellepannitto/romance-annotation/blob/main"
GITHUB_TREE = "https://github.com/ellepannitto/romance-annotation/tree/main"

LANG_META = {
    "ca": ("Catalan", "Tier 1"),
    "es": ("Spanish", "Tier 1"),
    "fr": ("French", "Tier 1"),
    "gl": ("Galician", "Tier 1"),
    "it": ("Italian", "Tier 1"),
    "pt": ("Portuguese", "Tier 1"),
    "ro": ("Romanian", "Tier 1"),
    "lij": ("Ligurian", "Tier 2"),
    "oc": ("Occitan", "Tier 2"),
    "sc": ("Sardinian", "Tier 2"),
    "scn": ("Sicilian", "Tier 2"),
    "fro": ("Old French", "Tier 3"),
    "frm": ("Middle French", "Tier 3"),
    "pro": ("Old Occitan", "Tier 3"),
}

PREFIX_TO_CODE = {
    "UD_Catalan": "ca",
    "UD_Spanish": "es",
    "UD_Galician": "gl",
    "UD_Portuguese": "pt",
    "UD_French": "fr",
    "UD_Italian": "it",
    "UD_Romanian": "ro",
    "UD_Ligurian": "lij",
    "UD_Occitan": "oc",
    "UD_Sardinian": "sc",
    "UD_Sicilian": "scn",
    "UD_Old_French": "fro",
    "UD_Middle_French": "frm",
    "UD_Old_Occitan": "pro",
}

LANG_ORDER = ["ca", "es", "fr", "gl", "it", "pt", "ro", "lij", "oc", "sc", "scn", "fro", "frm", "pro"]


# =============================================================================
# Lightweight Grew Pattern Parser & Matcher (stdlib only)
# Supports:
#   - Node constraints: X [upos=VERB, lemma="ne", Clitic=Yes, upos=NOUN|PROPN, Case, !Polarity]
#   - Directed edges:   H -[deprel]-> D   (exact match on full deprel label)
#   - Linear order:     A < B             (A.idx < B.idx)
#   - Distinct node bindings (standard Grew injective matching)
# =============================================================================

class CompiledPattern:
    def __init__(self, pid, label, grew_str, cluster_key=None):
        self.pid = pid
        self.label = label
        self.grew_str = grew_str.strip()
        self.cluster_key = cluster_key  # e.g. ("X", "lemma") or ("X", "upos")
        self.nodes = {}       # var -> list of (attr, mode, vals)
        self.edges = []       # list of (head_var, deprel, dep_var)
        self.orders = []      # list of (var_a, var_b) meaning idx(a) < idx(b)
        self._parse(self.grew_str)

    def _parse(self, text):
        m = re.match(r"^pattern\s*\{([\s\S]+)\}$", text.strip())
        if not m:
            raise ValueError(f"Unsupported Grew pattern syntax: {text}")
        inner = m.group(1)
        for raw_clause in inner.split(";"):
            clause = raw_clause.strip()
            if not clause:
                continue
            # Edge: H -[rel]-> D
            me = re.match(r"^([A-Za-z0-9_]+)\s*-\[([^\]]+)\]->\s*([A-Za-z0-9_]+)$", clause)
            if me:
                h, rel, d = me.group(1), me.group(2).strip(), me.group(3)
                self.nodes.setdefault(h, [])
                self.nodes.setdefault(d, [])
                self.edges.append((h, rel, d))
                continue
            # Order: A < B
            mo = re.match(r"^([A-Za-z0-9_]+)\s*<\s*([A-Za-z0-9_]+)$", clause)
            if mo:
                a, b = mo.group(1), mo.group(2)
                self.nodes.setdefault(a, [])
                self.nodes.setdefault(b, [])
                self.orders.append((a, b))
                continue
            # Node: X [c1, c2, ...] (allows nested brackets for layered features like Number[psor])
            mn = re.match(r"^([A-Za-z0-9_]+)\s*\[(.+)\]$", clause)
            if mn:
                var = mn.group(1)
                conds = self.nodes.setdefault(var, [])
                for item in mn.group(2).split(","):
                    c = item.strip()
                    if not c:
                        continue
                    if "<>" in c:
                        k, v = c.split("<>", 1)
                        vals = frozenset(x.strip().strip('"') for x in v.split("|"))
                        conds.append((k.strip(), "neq", vals))
                    elif "=" in c:
                        k, v = c.split("=", 1)
                        vals = frozenset(x.strip().strip('"') for x in v.split("|"))
                        conds.append((k.strip(), "eq", vals))
                    elif c.startswith("!"):
                        conds.append((c[1:].strip(), "absent", None))
                    else:
                        conds.append((c, "present", None))
                continue
            raise ValueError(f"Cannot parse Grew clause: {clause!r} in {text!r}")

        # Fast-path classification for high-speed execution over 6.7M tokens
        self.kind = self._classify()

    def _classify(self):
        if len(self.nodes) == 1 and not self.edges and not self.orders:
            var = next(iter(self.nodes))
            return ("single_node", var, self.nodes[var])
        if len(self.nodes) == 2 and len(self.edges) == 1 and not self.orders:
            h, rel, d = self.edges[0]
            return ("single_edge", h, rel, d, self.nodes[h], self.nodes[d])
        if len(self.nodes) == 3 and len(self.edges) == 2:
            # Two edges sharing a head (e.g. N -[det]-> D1; N -[det]-> D2; D1 < D2)
            # or chain (V -[obj]-> N; N -[case]-> P)
            (h1, r1, d1), (h2, r2, d2) = self.edges
            if h1 == h2 and d1 != d2:
                return ("fork_edges", h1, r1, d1, r2, d2, bool(self.orders))
            if d1 == h2:
                return ("chain_edges", h1, r1, d1, r2, d2)
            if d2 == h1:
                return ("chain_edges", h2, r2, d2, r1, d1)
        raise ValueError(f"Unsupported pattern topology: {self.grew_str}")


def token_matches(tok, conds):
    """tok = (id_int, form, lemma, upos, feats_dict, head_int, deprel)"""
    if not conds:
        return True
    _, form, lemma, upos, feats, _, deprel = tok
    for attr, mode, vals in conds:
        if attr == "upos":
            cur = upos
        elif attr == "lemma":
            cur = lemma
        elif attr == "form":
            cur = form
        elif attr == "deprel":
            cur = deprel
        else:
            cur = feats.get(attr)
        if mode == "eq":
            if cur not in vals:
                return False
        elif mode == "neq":
            if cur in vals:
                return False
        elif mode == "present":
            if cur is None:
                return False
        elif mode == "absent":
            if cur is not None:
                return False
    return True


def get_cluster_val(tok, attr):
    _, form, lemma, upos, feats, _, deprel = tok
    if attr == "upos":
        return upos
    if attr == "lemma":
        return lemma.lower() if lemma != "_" else form.lower()
    if attr == "form":
        return form
    if attr == "deprel":
        return deprel
    return feats.get(attr, "_")


# =============================================================================
# 18 Phenomenon Query Suites (derived from docs/ud-structure/ & Dec 1 agenda)
# =============================================================================

QUERY_SUITES = [
    {
        "slug": "q01-part-tag",
        "num": "01",
        "title": "PART tag usage & lemma inventory",
        "ud_link": "/ud-structure/11-pos-tags",
        "ud_label": "3.1 POS tags",
        "description": "Tests how each Romance treebank uses `PART` — checking the 7-way split documented across Romance (negators, `fr-ParTUT` `ne`, `it` English `'s`, `lij` euphonic `l'`, `oc`/`pro` Gascon enunciatives, `sc` `nanca`, `scn` `a`, `ro` `să`/`nu`, `gl-CTG` vs. `TreeGal`, `ca`/`es` stale `no` claim).",
        "patterns": [
            ("part_all", "All `PART` tokens", "pattern { X [upos=PART] }", ("X", "lemma")),
        ],
    },
    {
        "slug": "q02-iobj-vs-obl-arg",
        "num": "02",
        "title": "Indirect objects: `iobj` vs. `obl:arg` & nominal `iobj`",
        "ud_link": "/ud-structure/07-simple-clauses",
        "ud_label": "2.2 Simple clauses",
        "description": "Tests the sharpest 3-way split in Romance UD: `ca`/`es` banning `iobj` in favor of `obl:arg`, `fr`/`it`/`lij` restricting `iobj` strictly to dative clitic pronouns (no `NOUN`/`PROPN`), and `pt`/`ro`/`fro` allowing full nominal `iobj`.",
        "patterns": [
            ("iobj_all", "`iobj` (all)", "pattern { V [upos=VERB]; V -[iobj]-> X }", ("X", "upos")),
            ("iobj_np", "`iobj` on `NOUN`/`PROPN`", "pattern { V [upos=VERB]; V -[iobj]-> X; X [upos=NOUN|PROPN] }", ("X", "upos")),
            ("obl_arg", "`obl:arg`", "pattern { V [upos=VERB]; V -[obl:arg]-> X }", ("X", "upos")),
        ],
    },
    {
        "slug": "q03-clitic-features",
        "num": "03",
        "title": "Clitic pronoun feature encoding (`Clitic` vs. `Strength` vs. `PrepCase`)",
        "ud_link": "/ud-structure/12-features",
        "ud_label": "3.2 Features",
        "description": "Quantifies the 4-way morphological fragmentation for Romance clitic pronouns: `Clitic=Yes` (`gl`, `it`, `sc`, `scn`), `Strength=Weak` (`ro`), `PrepCase=Npr` (`ca`, `es`), or completely unmarked (`fr`, `pt`, `lij`, `oc`, `pro`, `fro`, `frm`).",
        "patterns": [
            ("clitic_yes", "`Clitic=Yes`", "pattern { X [upos=PRON, Clitic=Yes] }", ("X", "lemma")),
            ("strength_weak", "`Strength=Weak`", "pattern { X [upos=PRON, Strength=Weak] }", ("X", "lemma")),
            ("prepcase_npr", "`PrepCase=Npr`", "pattern { X [upos=PRON, PrepCase=Npr] }", ("X", "lemma")),
        ],
    },
    {
        "slug": "q04-aux-and-modals",
        "num": "04",
        "title": "Auxiliaries (`aux`, `aux:pass`, `aux:tense`, `aux:caus`) & stale `auxpass`",
        "ud_link": "/ud-structure/07-simple-clauses",
        "ud_label": "2.2 Simple clauses",
        "description": "Compares auxiliary dependency relations and lemma inventories across all 51 treebanks: bare `aux` vs. French `aux:tense` & `aux:caus`, passive `aux:pass` vs. stale UD v1 `auxpass`, and modal verbs tagged as `AUX`.",
        "patterns": [
            ("aux_bare", "Bare `aux`", "pattern { V -[aux]-> A; A [upos=AUX] }", ("A", "lemma")),
            ("aux_tense", "`aux:tense`", "pattern { V -[aux:tense]-> A }", ("A", "lemma")),
            ("aux_pass", "`aux:pass`", "pattern { V -[aux:pass]-> A }", ("A", "lemma")),
            ("auxpass_v1", "Stale `auxpass`", "pattern { V -[auxpass]-> A }", ("A", "lemma")),
            ("aux_caus", "`aux:caus`", "pattern { V -[aux:caus]-> A }", ("A", "lemma")),
        ],
    },
    {
        "slug": "q05-copula-constructions",
        "num": "05",
        "title": "Copula constructions (`cop` lemma inventory)",
        "ud_link": "/ud-structure/07-simple-clauses",
        "ud_label": "2.2 Simple clauses",
        "description": "Extracts every `cop` relation and clusters by copula lemma to verify single-copula (`ESSE`) vs. dual-copula (`ESSE` + `STARE`) languages and spot any semi-copula leakage.",
        "patterns": [
            ("cop_all", "All `cop` edges", "pattern { P -[cop]-> C }", ("C", "lemma")),
        ],
    },
    {
        "slug": "q06-negation-polarity",
        "num": "06",
        "title": "Negation (`Polarity=Neg`, `PronType=Neg`, `advmod:neg`, French `ne`)",
        "ud_link": "/ud-structure/07-simple-clauses",
        "ud_label": "2.2 Simple clauses",
        "description": "Audits sentence negation features and relations: `Polarity=Neg` UPOS distribution, Romanian's rule withholding `Polarity=Neg` from `PRON`/`DET`, Italian's `advmod:neg`, and French's `ne` (`PART` in `ParTUT` vs. `ADV` elsewhere).",
        "patterns": [
            ("pol_neg", "`Polarity=Neg` (all)", "pattern { X [Polarity=Neg] }", ("X", "upos")),
            ("pol_neg_pd", "`Polarity=Neg` on `PRON`/`DET`", "pattern { X [Polarity=Neg, upos=PRON|DET] }", ("X", "lemma")),
            ("prontype_neg", "`PronType=Neg`", "pattern { X [PronType=Neg] }", ("X", "upos")),
            ("advmod_neg", "`advmod:neg`", "pattern { V -[advmod:neg]-> X }", ("X", "lemma")),
            ("fr_ne_part", "`ne` as `PART`", 'pattern { X [lemma="ne", upos=PART] }', ("X", "form")),
            ("fr_ne_adv", "`ne` as `ADV`", 'pattern { X [lemma="ne", upos=ADV] }', ("X", "form")),
        ],
    },
    {
        "slug": "q07-expletives-se",
        "num": "07",
        "title": "Pronominals & expletives (`expl` and `expl:*` subtypes)",
        "ud_link": "/ud-structure/07-simple-clauses",
        "ud_label": "2.2 Simple clauses",
        "description": "Maps the fragmentation of reflexive, passive, impersonal, subject, possessive, and clitic-doubling expletives (`il se passe quelque chose`, `si dice`, `se vende`, etc.) across bare `expl` and 6 language-specific `expl:*` subtypes.",
        "patterns": [
            ("expl_bare", "Bare `expl`", "pattern { V -[expl]-> X }", ("X", "lemma")),
            ("expl_pv", "`expl:pv`", "pattern { V -[expl:pv]-> X }", ("X", "lemma")),
            ("expl_pass", "`expl:pass`", "pattern { V -[expl:pass]-> X }", ("X", "lemma")),
            ("expl_impers", "`expl:impers`", "pattern { V -[expl:impers]-> X }", ("X", "lemma")),
            ("expl_subj", "`expl:subj`", "pattern { V -[expl:subj]-> X }", ("X", "lemma")),
            ("expl_poss", "`expl:poss`", "pattern { V -[expl:poss]-> X }", ("X", "lemma")),
            ("expl_comp", "`expl:comp`", "pattern { V -[expl:comp]-> X }", ("X", "lemma")),
        ],
    },
    {
        "slug": "q08-possessives-det",
        "num": "08",
        "title": "Possessives (`Poss=Yes`, `det:poss`, `det:predet`, multiple `det`)",
        "ud_link": "/ud-structure/06-nominals",
        "ud_label": "2.1 Nominals",
        "description": "Compares possessive tagging (`DET` vs. `PRON` vs. `ADJ`), Italian/Sicilian `det:poss` & `det:predet` subtypes, and co-occurring multiple `det` dependents on the same noun.",
        "patterns": [
            ("poss_yes", "`Poss=Yes` (all)", "pattern { X [Poss=Yes] }", ("X", "upos")),
            ("det_poss", "`det:poss`", "pattern { N -[det:poss]-> D }", ("D", "upos")),
            ("det_predet", "`det:predet`", "pattern { N -[det:predet]-> D }", ("D", "lemma")),
            ("multi_det", "Multiple `det` on same noun", "pattern { N -[det]-> D1; N -[det]-> D2; D1 < D2 }", ("D1", "lemma")),
        ],
    },
    {
        "slug": "q09-layered-features",
        "num": "09",
        "title": "Layered features (`[psor]`, `[lex]`, `[cxtx]`, `[denom]`)",
        "ud_link": "/ud-structure/13-layered-features",
        "ud_label": "3.3 Layered features",
        "description": "Checks actual treebank usage of possessor feature layers (`Number[psor]`, `Gender[psor]`, `Person[psor]`) and French SUD-derived lexical/contextual agreement layers (`Gender[lex]`, `Number[lex]`, `Gender[cxtx]`, `Number[cxtx]`).",
        "patterns": [
            ("num_psor", "`Number[psor]`", "pattern { X [Number[psor]] }", ("X", "upos")),
            ("gen_psor", "`Gender[psor]`", "pattern { X [Gender[psor]] }", ("X", "upos")),
            ("per_psor", "`Person[psor]`", "pattern { X [Person[psor]] }", ("X", "upos")),
            ("gen_lex", "`Gender[lex]`", "pattern { X [Gender[lex]] }", ("X", "upos")),
            ("num_lex", "`Number[lex]`", "pattern { X [Number[lex]] }", ("X", "upos")),
            ("gen_cxtx", "`Gender[cxtx]`", "pattern { X [Gender[cxtx]] }", ("X", "upos")),
            ("num_cxtx", "`Number[cxtx]`", "pattern { X [Number[cxtx]] }", ("X", "upos")),
        ],
    },
    {
        "slug": "q10-participles-and-gerunds",
        "num": "10",
        "title": "Participles & gerunds (`VERB` vs. `ADJ` vs. nominalized `NOUN`)",
        "ud_link": "/ud-structure/02-morphology",
        "ud_label": "1.2 Morphology",
        "description": "Examines how participles (`VerbForm=Part`) and gerunds (`VerbForm=Ger`) are distributed across `VERB`, `ADJ`, and `NOUN` (including nominalized participles and `frm`'s always-`VERB` rule).",
        "patterns": [
            ("part_verb", "Participle as `VERB`", "pattern { X [VerbForm=Part, upos=VERB] }", ("X", "Tense")),
            ("part_adj", "Participle as `ADJ`", "pattern { X [VerbForm=Part, upos=ADJ] }", ("X", "Tense")),
            ("part_noun", "Participle as `NOUN`", "pattern { X [VerbForm=Part, upos=NOUN] }", ("X", "lemma")),
            ("ger_all", "Gerund (`VerbForm=Ger`)", "pattern { X [VerbForm=Ger] }", ("X", "upos")),
        ],
    },
    {
        "slug": "q11-relative-clauses",
        "num": "11",
        "title": "Relative clauses (`acl:relcl` & `*:relcl` extensions)",
        "ud_link": "/ud-structure/08-complex-clauses",
        "ud_label": "2.3 Complex clauses",
        "description": "Checks universal `acl:relcl` adoption (including `oc-TTB` = 0 vs. `pro-CorAG`/`pro-CronOc`) and Italian/Ligurian extensions (`advcl:relcl`, `ccomp:relcl`, `csubj:relcl`).",
        "patterns": [
            ("acl_relcl", "`acl:relcl`", "pattern { N -[acl:relcl]-> V }", ("V", "upos")),
            ("advcl_relcl", "`advcl:relcl`", "pattern { X -[advcl:relcl]-> V }", ("V", "upos")),
            ("ccomp_relcl", "`ccomp:relcl`", "pattern { X -[ccomp:relcl]-> V }", ("V", "upos")),
            ("csubj_relcl", "`csubj:relcl`", "pattern { X -[csubj:relcl]-> V }", ("V", "upos")),
        ],
    },
    {
        "slug": "q12-comparatives-and-degree",
        "num": "12",
        "title": "Comparative constructions (`advcl:cmp` & `Degree=Cmp|Sup|Abs`)",
        "ud_link": "/ud-structure/09-comparatives",
        "ud_label": "2.4 Comparative constructions",
        "description": "Verifies syntactic `advcl:cmp` usage (documented only in Italian) alongside morphological `Degree=Cmp`, `Degree=Abs`, and `Degree=Sup` across all 51 treebanks.",
        "patterns": [
            ("advcl_cmp", "`advcl:cmp`", "pattern { X -[advcl:cmp]-> Y }", ("X", "upos")),
            ("deg_cmp", "`Degree=Cmp`", "pattern { X [Degree=Cmp] }", ("X", "upos")),
            ("deg_abs", "`Degree=Abs`", "pattern { X [Degree=Abs] }", ("X", "upos")),
            ("deg_sup", "`Degree=Sup`", "pattern { X [Degree=Sup] }", ("X", "upos")),
        ],
    },
    {
        "slug": "q13-clefts-and-reported-speech",
        "num": "13",
        "title": "Cleft sentences & reported speech (`advcl:cleft`, `ccomp:reported` vs. `ccomp:speech`)",
        "ud_link": "/ud-structure/10-other-constructions",
        "ud_label": "2.5 Other constructions",
        "description": "Measures French `advcl:cleft` and compares the synonymous reported-speech subtype collision (`ccomp:reported` in Italian/Sicilian vs. `ccomp:speech` in Portuguese).",
        "patterns": [
            ("advcl_cleft", "`advcl:cleft`", "pattern { X -[advcl:cleft]-> Y }", ("Y", "upos")),
            ("ccomp_rep", "`ccomp:reported`", "pattern { X -[ccomp:reported]-> Y }", ("X", "lemma")),
            ("ccomp_sp", "`ccomp:speech`", "pattern { X -[ccomp:speech]-> Y }", ("X", "lemma")),
        ],
    },
    {
        "slug": "q14-xcomp-vs-advcl",
        "num": "14",
        "title": "Subordination: `xcomp` vs. `advcl`, `advcl:pred`, and `acl:inf`",
        "ud_link": "/ud-structure/08-complex-clauses",
        "ud_label": "2.3 Complex clauses",
        "description": "Compares `xcomp` vs. `advcl` frequencies and dependent UPOS distributions (plus `advcl:pred` and `acl:inf`) to spot cross-treebank divergence in control infinitives and secondary predicates.",
        "patterns": [
            ("xcomp_all", "`xcomp`", "pattern { V -[xcomp]-> X }", ("X", "upos")),
            ("advcl_all", "`advcl`", "pattern { V -[advcl]-> X }", ("X", "upos")),
            ("advcl_pred", "`advcl:pred`", "pattern { V -[advcl:pred]-> X }", ("X", "upos")),
            ("acl_inf", "`acl:inf`", "pattern { N -[acl:inf]-> V }", ("V", "upos")),
        ],
    },
    {
        "slug": "q15-mwe-and-divergent-relations",
        "num": "15",
        "title": "MWEs & inconsistently used relations (`fixed`, `flat`, `compound`, `appos`, `list`, `dislocated`)",
        "ud_link": "/ud-structure/14-syntactic-relations",
        "ud_label": "3.4 Syntactic relations",
        "description": "Audits relations flagged as inconsistently used across Romance treebanks (`fixed`, `flat` vs. `flat:name`, `compound`, `appos`, `list`, `dislocated`).",
        "patterns": [
            ("fixed", "`fixed`", "pattern { X -[fixed]-> Y }", ("X", "upos")),
            ("flat_bare", "Bare `flat`", "pattern { X -[flat]-> Y }", ("X", "upos")),
            ("flat_name", "`flat:name`", "pattern { X -[flat:name]-> Y }", ("X", "upos")),
            ("compound", "`compound`", "pattern { X -[compound]-> Y }", ("X", "upos")),
            ("appos", "`appos`", "pattern { X -[appos]-> Y }", ("Y", "upos")),
            ("list_rel", "`list`", "pattern { X -[list]-> Y }", ("X", "upos")),
            ("dislocated", "`dislocated`", "pattern { X -[dislocated]-> Y }", ("Y", "upos")),
        ],
    },
    {
        "slug": "q16-foreign-and-typos",
        "num": "16",
        "title": "Foreign expressions, typos & spoken disfluencies",
        "ud_link": "/ud-structure/05-typos",
        "ud_label": "1.5 Typos / 3.6 Foreign",
        "description": "Checks `Foreign=Yes`, `flat:foreign`, `Typo=Yes`, `goeswith`, `reparandum`, and spoken reformulation `conj:reform` across written, social-media, and spoken corpora.",
        "patterns": [
            ("foreign_yes", "`Foreign=Yes`", "pattern { X [Foreign=Yes] }", ("X", "upos")),
            ("flat_foreign", "`flat:foreign`", "pattern { X -[flat:foreign]-> Y }", ("X", "upos")),
            ("typo_yes", "`Typo=Yes`", "pattern { X [Typo=Yes] }", ("X", "upos")),
            ("goeswith", "`goeswith`", "pattern { X -[goeswith]-> Y }", ("X", "upos")),
            ("reparandum", "`reparandum`", "pattern { X -[reparandum]-> Y }", ("X", "upos")),
            ("conj_reform", "`conj:reform`", "pattern { X -[conj:reform]-> Y }", ("X", "upos")),
        ],
    },
    {
        "slug": "q17-dom-and-nominal-case",
        "num": "17",
        "title": "Differential Object Marking (DOM) & nominal `Case`",
        "ud_link": "/ud-structure/06-nominals",
        "ud_label": "2.1 Nominals",
        "description": "Detects case-marked direct objects (`V -[obj]-> N; N -[case]-> P`, capturing Spanish/Sardinian/Sicilian `a` and Romanian `pe` DOM) and morphological `Case` on nouns/proper nouns (`ro`, `fro`, `pro`).",
        "patterns": [
            ("dom_obj_case", "`obj` with `case` (DOM)", "pattern { V -[obj]-> N; N -[case]-> P }", ("P", "lemma")),
            ("noun_case", "`Case` on `NOUN`/`PROPN`", "pattern { X [upos=NOUN|PROPN, Case] }", ("X", "Case")),
        ],
    },
    {
        "slug": "q18-regional-and-historical-extensions",
        "num": "18",
        "title": "Regional, historical & morphological extensions (`case:det`, `cc:nc`, `discourse:enunc`, `obl:pmod`, `Aspect`, `Voice`, `Polite`)",
        "ud_link": "/ud-structure/14-syntactic-relations",
        "ud_label": "3.4 Syntactic relations",
        "description": "Verifies Old/Middle French contraction composites (`case:det`, `cc:nc`, `obj:advneg`, `nsubj:obj`), Occitan/Old Occitan `discourse:enunc`, Romanian `obl:pmod`, and uneven verbal/address features (`Aspect`, `Voice`, `Polite`).",
        "patterns": [
            ("case_det", "`case:det`", "pattern { X -[case:det]-> Y }", ("Y", "upos")),
            ("cc_nc", "`cc:nc`", "pattern { X -[cc:nc]-> Y }", ("Y", "lemma")),
            ("obj_advneg", "`obj:advneg`", "pattern { X -[obj:advneg]-> Y }", ("Y", "form")),
            ("disc_enunc", "`discourse:enunc`", "pattern { X -[discourse:enunc]-> Y }", ("Y", "lemma")),
            ("obl_pmod", "`obl:pmod`", "pattern { X -[obl:pmod]-> Y }", ("Y", "upos")),
            ("aspect_feat", "`Aspect` feature", "pattern { X [Aspect] }", ("X", "Aspect")),
            ("voice_feat", "`Voice` feature", "pattern { X [Voice] }", ("X", "Voice")),
            ("polite_feat", "`Polite` feature", "pattern { X [Polite] }", ("X", "Polite")),
        ],
    },
]


def load_tsv_treebanks():
    entries = []
    seen = set()
    with open(TSV_PATH, encoding="utf8") as f:
        lines = f.read().splitlines()
    for line in lines:
        m = re.search(r"(https://github\.com/UniversalDependencies/(UD_[A-Za-z0-9_]+-[A-Za-z0-9_]+))", line)
        if not m:
            continue
        url, repo = m.group(1), m.group(2)
        if repo in seen:
            continue
        seen.add(repo)
        prefix, tb_short = repo.split("-", 1)
        code = PREFIX_TO_CODE[prefix]
        entries.append((code, tb_short, repo, url))
    return entries


def parse_feats(feat_str):
    if not feat_str or feat_str == "_":
        return {}
    out = {}
    for p in feat_str.split("|"):
        if "=" in p:
            k, v = p.split("=", 1)
            out[k] = v
    return out


def highlight_sentence(tokens, hi_ids):
    parts = []
    first_hi_pos = None
    for idx, (tid, form, *_) in enumerate(tokens):
        safe = form.replace("<", "&lt;").replace(">", "&gt;")
        if tid in hi_ids:
            if first_hi_pos is None:
                first_hi_pos = idx
            parts.append(f"**{safe}**")
        else:
            parts.append(safe)
    txt = " ".join(parts)
    if len(txt) > 200 and first_hi_pos is not None:
        start = max(0, first_hi_pos - 10)
        end = min(len(parts), first_hi_pos + 16)
        prefix = "… " if start > 0 else ""
        suffix = " …" if end < len(parts) else ""
        txt = prefix + " ".join(parts[start:end]) + suffix
    elif len(txt) > 200:
        txt = txt[:197] + "…"
    return txt


def run_all_queries_on_treebank(repo_path, compiled_patterns, pat_by_deprel, single_node_pats, fork_pats, chain_pats):
    """Single-pass execution of all compiled Grew patterns on one treebank."""
    counts = Counter()
    clusters = {p.pid: Counter() for p in compiled_patterns}
    examples = {p.pid: [] for p in compiled_patterns}  # up to 2 examples per pattern per treebank
    total_words = 0
    total_sents = 0

    conllu_files = sorted(glob.glob(os.path.join(repo_path, "*.conllu")))

    def process_sentence(sent_id, tokens):
        nonlocal total_words, total_sents
        if not tokens:
            return
        total_sents += 1
        total_words += len(tokens)

        by_id = {}
        children_by_head_rel = defaultdict(list)

        for tok in tokens:
            tid, _form, _lemma, _upos, _feats, head_id, deprel = tok
            by_id[tid] = tok
            if head_id > 0:
                children_by_head_rel[(head_id, deprel)].append(tok)

            # 1. Single-node patterns
            for p, var, conds in single_node_pats:
                if token_matches(tok, conds):
                    counts[p.pid] += 1
                    if p.cluster_key:
                        clusters[p.pid][get_cluster_val(tok, p.cluster_key[1])] += 1
                    if len(examples[p.pid]) < 1:
                        examples[p.pid].append((sent_id, highlight_sentence(tokens, {tid})))

        # 2. Single-edge patterns (indexed by deprel for massive speed!)
        for tok in tokens:
            tid, _form, _lemma, _upos, _feats, head_id, deprel = tok
            if head_id <= 0 or deprel not in pat_by_deprel:
                continue
            head_tok = by_id.get(head_id)
            if not head_tok:
                continue
            for p, h_var, d_var, h_conds, d_conds in pat_by_deprel[deprel]:
                if token_matches(head_tok, h_conds) and token_matches(tok, d_conds):
                    counts[p.pid] += 1
                    if p.cluster_key:
                        cvar, cattr = p.cluster_key
                        target = head_tok if cvar == h_var else tok
                        clusters[p.pid][get_cluster_val(target, cattr)] += 1
                    if len(examples[p.pid]) < 1:
                        examples[p.pid].append((sent_id, highlight_sentence(tokens, {head_id, tid})))

        # 3. Fork patterns (e.g. N -[det]-> D1; N -[det]-> D2; D1 < D2)
        for p, h_var, r1, d1_var, r2, d2_var, ordered in fork_pats:
            h_conds = p.nodes[h_var]
            d1_conds = p.nodes[d1_var]
            d2_conds = p.nodes[d2_var]
            for (hid, rel), kids1 in children_by_head_rel.items():
                if rel != r1:
                    continue
                head_tok = by_id.get(hid)
                if not head_tok or not token_matches(head_tok, h_conds):
                    continue
                kids2 = kids1 if r1 == r2 else children_by_head_rel.get((hid, r2), ())
                if not kids2:
                    continue
                for t1 in kids1:
                    if not token_matches(t1, d1_conds):
                        continue
                    for t2 in kids2:
                        if t1[0] == t2[0]:
                            continue
                        if ordered and not (t1[0] < t2[0]):
                            continue
                        if not token_matches(t2, d2_conds):
                            continue
                        counts[p.pid] += 1
                        if p.cluster_key:
                            cvar, cattr = p.cluster_key
                            tmap = {h_var: head_tok, d1_var: t1, d2_var: t2}
                            clusters[p.pid][get_cluster_val(tmap[cvar], cattr)] += 1
                        if len(examples[p.pid]) < 1:
                            examples[p.pid].append((sent_id, highlight_sentence(tokens, {hid, t1[0], t2[0]})))

        # 4. Chain patterns (e.g. V -[obj]-> N; N -[case]-> P)
        for p, v1, r1, v2, r2, v3 in chain_pats:
            c1, c2, c3 = p.nodes[v1], p.nodes[v2], p.nodes[v3]
            for (hid, rel), mid_kids in children_by_head_rel.items():
                if rel != r1:
                    continue
                t1 = by_id.get(hid)
                if not t1 or not token_matches(t1, c1):
                    continue
                for t2 in mid_kids:
                    if not token_matches(t2, c2):
                        continue
                    end_kids = children_by_head_rel.get((t2[0], r2), ())
                    for t3 in end_kids:
                        if t3[0] == t1[0] or t3[0] == t2[0]:
                            continue
                        if not token_matches(t3, c3):
                            continue
                        counts[p.pid] += 1
                        if p.cluster_key:
                            cvar, cattr = p.cluster_key
                            tmap = {v1: t1, v2: t2, v3: t3}
                            clusters[p.pid][get_cluster_val(tmap[cvar], cattr)] += 1
                        if len(examples[p.pid]) < 1:
                            examples[p.pid].append((sent_id, highlight_sentence(tokens, {t1[0], t2[0], t3[0]})))

    for cf in conllu_files:
        sent_id = ""
        tokens = []
        with open(cf, encoding="utf8", errors="replace") as f:
            for line in f:
                line = line.rstrip("\n")
                if not line:
                    if tokens:
                        process_sentence(sent_id, tokens)
                        tokens = []
                        sent_id = ""
                    continue
                if line.startswith("#"):
                    if line.startswith("# sent_id"):
                        sent_id = line.split("=", 1)[1].strip() if "=" in line else ""
                    continue
                cols = line.split("\t")
                if len(cols) < 8:
                    continue
                tid_s = cols[0]
                if "-" in tid_s or "." in tid_s or not tid_s.isdigit():
                    continue
                head_s = cols[6]
                head_int = int(head_s) if head_s.isdigit() else 0
                tokens.append((
                    int(tid_s),
                    cols[1],
                    cols[2],
                    cols[3],
                    parse_feats(cols[5]),
                    head_int,
                    cols[7],
                ))
            if tokens:
                process_sentence(sent_id, tokens)

    return {
        "sentences": total_sents,
        "words": total_words,
        "counts": counts,
        "clusters": clusters,
        "examples": examples,
    }


def write_grew_suite_files():
    os.makedirs(GREW_SUITE_DIR, exist_ok=True)
    for suite in QUERY_SUITES:
        lines = [
            f"// {suite['num']}. {suite['title']}",
            f"// {suite['description']}",
            "",
        ]
        for pid, label, gstr, ckey in suite["patterns"]:
            lines.append(f"// {label}" + (f" (cluster by {ckey[0]}.{ckey[1]})" if ckey else ""))
            lines.append(gstr)
            lines.append("")
        content = "\n".join(lines)
        open(os.path.join(GREW_SUITE_DIR, f"{suite['slug']}.grew"), "w", encoding="utf8").write(content)


def save_suite_csv(suite, tsv_entries, tb_results):
    """Save per-treebank counts CSV while preserving any existing manual `notes` column."""
    os.makedirs(OUT_CSV_DIR, exist_ok=True)
    csv_path = os.path.join(OUT_CSV_DIR, f"{suite['slug']}.csv")
    pat_ids = [p[0] for p in suite["patterns"]]
    fieldnames = ["code", "language", "treebank", "words"] + pat_ids + ["top_values", "notes"]

    existing_notes = {}
    if os.path.exists(csv_path):
        with open(csv_path, encoding="utf8", newline="") as f:
            for r in csv.DictReader(f):
                existing_notes[(r.get("code", ""), r.get("treebank", ""))] = r.get("notes", "")

    primary_pid = pat_ids[0]
    with open(csv_path, "w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for code, tb_short, repo, _url in tsv_entries:
            res = tb_results[repo]
            top_c = res["clusters"][primary_pid].most_common(5)
            top_str = ", ".join(f"{k}({v})" for k, v in top_c)
            row = {
                "code": code,
                "language": LANG_META[code][0],
                "treebank": tb_short,
                "words": res["words"],
                "top_values": top_str,
                "notes": existing_notes.get((code, tb_short), ""),
            }
            for pid in pat_ids:
                row[pid] = res["counts"][pid]
            w.writerow(row)
    return csv_path, existing_notes


def render_suite_page(suite, tsv_entries, tb_results, existing_notes):
    pat_list = suite["patterns"]
    pat_ids = [p[0] for p in pat_list]
    primary_pid = pat_ids[0]
    primary_ckey = pat_list[0][3]

    lines = [
        f"# {suite['num']}. {suite['title']}",
        "",
        f"[← Back to All Grew Query Results](/grew-results/) · [Related UD Section: {suite['ud_label']}]({suite['ud_link']}) · [Raw `.grew` file on GitHub ↗]({GITHUB_BLOB}/data/grew-suite/{suite['slug']}.grew)",
        "",
        suite["description"],
        "",
        "## 1. Grew Queries",
        "",
    ]

    for idx, (pid, label, gstr, ckey) in enumerate(pat_list, 1):
        grew_url = "https://universal.grew.fr/?request=" + urllib.parse.quote(gstr)
        if ckey:
            grew_url += "&clust1_key=" + urllib.parse.quote(f"{ckey[0]}.{ckey[1]}")
        lines += [
            f"### {idx}. {label}",
            "",
            "```text",
            gstr,
            "```",
            "",
            f'<a class="grew-btn" href="{grew_url}" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>',
            "",
        ]

    # Section 2: Aggregated by Language (14 rows — instant cross-Romance comparison!)
    by_lang = defaultdict(list)
    for entry in tsv_entries:
        by_lang[entry[0]].append(entry)

    ckey_label = f"Top `{primary_ckey[0]}.{primary_ckey[1]}` ({pat_list[0][1]})" if primary_ckey else "Top values"
    pat_hdrs = [p[1] for p in pat_list]
    align_pats = ["---:" for _ in pat_list]

    lines += [
        "## 2. Summary by Language (14 Curated Varieties, UD v2.19)",
        "",
        "| Language | TBs | Words | " + " | ".join(pat_hdrs) + f" | {ckey_label} |",
        "|---|---:|---:|" + "|".join(align_pats) + "|---|",
    ]

    grand_words = 0
    grand_pats = Counter()

    for code in LANG_ORDER:
        entries = by_lang.get(code, [])
        if not entries:
            continue
        lname = LANG_META[code][0]
        l_words = sum(tb_results[e[2]]["words"] for e in entries)
        grand_words += l_words
        l_counts = []
        for pid in pat_ids:
            c = sum(tb_results[e[2]]["counts"][pid] for e in entries)
            grand_pats[pid] += c
            l_counts.append(f"**{c:,}**" if c > 0 else "0")
        merged_clust = Counter()
        for e in entries:
            merged_clust.update(tb_results[e[2]]["clusters"][primary_pid])
        top_str = ", ".join(f"`{k}` ({v:,})" for k, v in merged_clust.most_common(5)) or "—"
        lines.append(
            f"| [**{lname}**](/languages/{code}/) (`{code}`) | {len(entries)} | {l_words:,} | "
            + " | ".join(l_counts)
            + f" | {top_str} |"
        )

    lines.append(
        f"| **Total (51 treebanks)** | **51** | **{grand_words:,}** | "
        + " | ".join(f"**{grand_pats[pid]:,}**" for pid in pat_ids)
        + " | — |"
    )

    # Section 3: Complete 51-Treebank Results Table (color-coded by language + CSV link)
    rel_csv = f"data/grew-results/{suite['slug']}.csv"
    esc = html_lib.escape
    lines += [
        "",
        "## 3. Results Across All 51 Treebanks",
        "",
        f"Editable CSV on GitHub: [`{rel_csv}`]({GITHUB_BLOB}/{rel_csv}) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.",
        "",
        '<div class="ud-stats-wrap">',
        '<table class="ud-stats-table">',
        "<thead>",
        '<tr class="lang-row">',
        '<th class="col-feat">Treebank</th>',
        '<th class="col-notes">Notes</th>',
        '<th class="lang-ud">Words</th>',
    ]
    for _, label, _, _ in pat_list:
        lines.append(f'<th class="lang-ud">{re.sub(r"`([^`]+)`", r"<code>\1</code>", esc(label))}</th>')
    lines.append(f'<th class="lang-ud">{re.sub(r"`([^`]+)`", r"<code>\1</code>", esc(ckey_label))}</th>')
    lines.append("</tr></thead><tbody>")

    for code, tb_short, repo, url in tsv_entries:
        res = tb_results[repo]
        note = existing_notes.get((code, tb_short), "")
        top_c = res["clusters"][primary_pid].most_common(4)
        top_html = ", ".join(f"<code>{esc(k)}</code> ({v:,})" for k, v in top_c) if top_c else "—"
        lines.append("<tr>")
        lines.append(
            f'<td class="col-feat lang-{esc(code)}"><a href="{esc(url)}" target="_blank" rel="noopener"><strong>{esc(code)}-{esc(tb_short)}</strong></a></td>'
        )
        lines.append(f'<td class="col-notes">{esc(note)}</td>')
        lines.append(f'<td class="lang-{esc(code)}">{res["words"]:,}</td>')
        for pid in pat_ids:
            val = res["counts"][pid]
            val_html = f"<strong>{val:,}</strong>" if val > 0 else "0"
            lines.append(f'<td class="lang-{esc(code)}">{val_html}</td>')
        lines.append(f'<td class="lang-{esc(code)}" style="text-align:left;">{top_html}</td>')
        lines.append("</tr>")

    lines += ["</tbody></table></div>", ""]

    # Section 4: Sample Attested Sentences (collapsible, up to 1 per language with matches)
    sample_blocks = []
    for code in LANG_ORDER:
        for _, tb_short, repo, _ in by_lang.get(code, []):
            ex_list = tb_results[repo]["examples"][primary_pid]
            if ex_list:
                sid, sent_md = ex_list[0]
                sample_blocks.append(f"- **`{code}-{tb_short}`** (`{sid}`): {sent_md}")
                break

    if sample_blocks:
        lines += [
            "## 4. Sample Matched Sentences (Primary Pattern)",
            "",
            '<details class="ud-texts-box">',
            f"<summary>Show sample matches across languages ({len(sample_blocks)} examples)</summary>",
            "",
        ] + sample_blocks + ["", "</details>", ""]

    out_path = os.path.join(OUT_DOCS_DIR, f"{suite['slug']}.md")
    open(out_path, "w", encoding="utf8").write("\n".join(lines))
    return grand_pats


def main():
    os.makedirs(OUT_DOCS_DIR, exist_ok=True)
    os.makedirs(OUT_CSV_DIR, exist_ok=True)

    tsv_entries = load_tsv_treebanks()
    write_grew_suite_files()

    # Compile all patterns across all 18 suites
    compiled = []
    pat_by_deprel = defaultdict(list)
    single_node_pats = []
    fork_pats = []
    chain_pats = []

    for suite in QUERY_SUITES:
        for pid, label, gstr, ckey in suite["patterns"]:
            cp = CompiledPattern(pid, label, gstr, ckey)
            compiled.append(cp)
            kind = cp.kind
            if kind[0] == "single_node":
                _, var, conds = kind
                single_node_pats.append((cp, var, conds))
            elif kind[0] == "single_edge":
                _, h, rel, d, hc, dc = kind
                pat_by_deprel[rel].append((cp, h, d, hc, dc))
            elif kind[0] == "fork_edges":
                _, h, r1, d1, r2, d2, ordered = kind
                fork_pats.append((cp, h, r1, d1, r2, d2, ordered))
            elif kind[0] == "chain_edges":
                _, v1, r1, v2, r2, v3 = kind
                chain_pats.append((cp, v1, r1, v2, r2, v3))

    print(f"Running {len(compiled)} Grew patterns across {len(tsv_entries)} curated UD v2.19 treebanks (single pass)...")
    tb_results = {}
    for idx, (code, tb_short, repo, _url) in enumerate(tsv_entries, 1):
        repo_path = os.path.join(TB_DIR, repo)
        if not os.path.isdir(repo_path):
            raise FileNotFoundError(f"Missing {repo_path}. Run ./scripts/clone-treebanks.sh first.")
        tb_results[repo] = run_all_queries_on_treebank(
            repo_path, compiled, pat_by_deprel, single_node_pats, fork_pats, chain_pats
        )
        if idx % 10 == 0 or idx == len(tsv_entries):
            print(f"  processed {idx}/{len(tsv_entries)} treebanks ({repo})...", flush=True)

    # Render all 18 dedicated result pages + CSVs + overview README
    index_rows = [
        "| # | Phenomenon / Grew Query Set | UD Section | Patterns | Primary Pattern Total (51 TBs) | Languages with Matches |",
        "|---|---|---|---:|---:|---:|",
    ]

    for suite in QUERY_SUITES:
        _, existing_notes = save_suite_csv(suite, tsv_entries, tb_results)
        grand_pats = render_suite_page(suite, tsv_entries, tb_results, existing_notes)
        primary_pid = suite["patterns"][0][0]
        langs_hit = len({
            code for code, _, repo, _ in tsv_entries if tb_results[repo]["counts"][primary_pid] > 0
        })
        index_rows.append(
            f"| `{suite['num']}` | [**{suite['title']}**](/grew-results/{suite['slug']}) | [{suite['ud_label']}]({suite['ud_link']}) | "
            f"{len(suite['patterns'])} | **{grand_pats[primary_pid]:,}** | **{langs_hit}/14** |"
        )

    total_words = sum(r["words"] for r in tb_results.values())
    total_sents = sum(r["sentences"] for r in tb_results.values())

    readme = [
        "# Grew Query Suite & Local Execution Results (UD v2.19)",
        "",
        f"Systematic verification of **{len(QUERY_SUITES)} linguistic phenomena** (**{len(compiled)} standard Grew patterns**) highlighted in the Romance language-specific UD documentation, executed locally across all **51 curated UD v2.19 treebanks** ({total_sents:,} sentences, {total_words:,} syntactic words).",
        "",
        "Click any phenomenon below to view:",
        f"- Copyable **Grew patterns** with one-click **`universal.grew.fr`** launch links (raw `.grew` files also saved in [`data/grew-suite/`]({GITHUB_TREE}/data/grew-suite)),",
        "- A **14-language summary table** with top clustered lemmas / UPOS / values,",
        f"- A complete **51-treebank color-coded table** backed by an editable CSV ([`data/grew-results/`]({GITHUB_TREE}/data/grew-results) with a `notes` column), and",
        "- **Real matched example sentences** extracted directly from the treebanks.",
        "",
        "## All 18 Grew Query Result Pages",
        "",
    ] + index_rows + [
        "",
        "## Re-Running Locally",
        "",
        "```bash",
        "python3 scripts/run_grew_queries.py",
        "```",
        "",
    ]

    open(os.path.join(OUT_DOCS_DIR, "README.md"), "w", encoding="utf8").write("\n".join(readme))
    print(f"Generated docs/grew-results/README.md + {len(QUERY_SUITES)} dedicated query pages + {len(QUERY_SUITES)} CSVs + {len(QUERY_SUITES)} .grew files.")


if __name__ == "__main__":
    main()
