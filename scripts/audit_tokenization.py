#!/usr/bin/env python3
"""
Comprehensive Tokenization & Sentence-Splitting Audit across all 51 curated
UD v2.19 Romance treebanks (from treebank-list.tsv).

Covers six dimensions:
  1. Full MWT vocabulary across all 14 languages & all ADP combinations
  2. Syntactic words (upos != PUNCT) containing punctuation characters
  3. Apostrophe splitting & attachment (left, right, standalone, MWT, internal)
  4. Hyphen ("-") splitting & attachment (standalone, left, right, MWT, internal)
  5. Compounds (hyphenated MWTs, hyphen-split non-MWTs, unsplit hyphenated words,
     and `compound` / `compound:*` relations — Portuguese vs. all other Romance)
  6. Sentence splitting (lengths, final/internal punctuation, lowercase starts,
     parataxis, newdoc/newpar metadata)

Outputs machine-readable tables under data/tokenization-audit/ and prints a
compact summary to stdout.
"""

import csv
import glob
import json
import os
import re
import statistics
import unicodedata
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSV_PATH = os.path.join(ROOT, "treebank-list.tsv")
TB_DIR = os.path.join(ROOT, "treebanks")
OUT_DIR = os.path.join(ROOT, "data", "tokenization-audit")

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

LANG_NAMES = {
    "ca": "Catalan",
    "es": "Spanish",
    "fr": "French",
    "gl": "Galician",
    "it": "Italian",
    "pt": "Portuguese",
    "ro": "Romanian",
    "lij": "Ligurian",
    "oc": "Occitan",
    "sc": "Sardinian",
    "scn": "Sicilian",
    "fro": "Old French",
    "frm": "Middle French",
    "pro": "Old Occitan",
}

APOS_CHARS = {"'", "\u2019", "\u02bc", "\u2018"}  # ', ’, ʼ, ‘
HYPHEN_CHARS = {"-", "\u2010", "\u2011"}          # -, ‐, ‑
DASH_CHARS = {"-", "\u2010", "\u2011", "\u2013", "\u2014"}


def load_tsv_treebanks():
    entries = []
    seen = set()
    with open(TSV_PATH, encoding="utf8") as f:
        for line in f:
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


def has_space_after_no(misc):
    if not misc or misc == "_":
        return False
    return "SpaceAfter=No" in misc.split("|")


def iter_sentences(repo_path):
    """Yield (comments, mwt_list, tokens) per sentence across all .conllu splits."""
    for fp in sorted(glob.glob(os.path.join(repo_path, "*.conllu"))):
        comments = []
        mwts = []      # (start_int, end_int, form, misc)
        tokens = []    # dict per syntactic word
        with open(fp, encoding="utf8") as f:
            for raw in f:
                line = raw.rstrip("\r\n")
                if not line:
                    if tokens:
                        yield comments, mwts, tokens
                    comments, mwts, tokens = [], [], []
                    continue
                if line.startswith("#"):
                    comments.append(line)
                    continue
                cols = line.split("\t")
                if len(cols) != 10:
                    continue
                tid = cols[0]
                if "." in tid:
                    continue  # empty node
                if "-" in tid:
                    a, b = tid.split("-", 1)
                    mwts.append((int(a), int(b), cols[1], cols[9]))
                    continue
                tokens.append({
                    "id": int(tid),
                    "form": cols[1],
                    "lemma": cols[2],
                    "upos": cols[3],
                    "xpos": cols[4],
                    "feats": cols[5],
                    "head": int(cols[6]) if cols[6].isdigit() else 0,
                    "deprel": cols[7],
                    "misc": cols[9],
                    "no_space": has_space_after_no(cols[9]),
                })
        if tokens:
            yield comments, mwts, tokens


def punct_chars_in(s):
    return [ch for ch in s if unicodedata.category(ch).startswith("P")]


def classify_punct_char(ch):
    if ch in APOS_CHARS:
        return "apostrophe"
    if ch in HYPHEN_CHARS:
        return "hyphen"
    if ch in {"\u2013", "\u2014"}:
        return "dash"
    if ch == ".":
        return "period"
    if ch == ",":
        return "comma"
    if ch == "/":
        return "slash"
    if ch == ":":
        return "colon"
    if ch == ";":
        return "semicolon"
    if ch in {"·", "•", "‧"}:
        return "middle_dot"
    if ch in {"(", ")", "[", "]", "{", "}"}:
        return "bracket"
    if ch in {'"', "«", "»", "“", "”"}:
        return "quote"
    if ch in {"?", "!", "¿", "¡"}:
        return "excl_quest"
    if ch == "_":
        return "underscore"
    return "other_punct"


def top_fmt(counter, n=8):
    return "; ".join(f"{k} ({v:,})" for k, v in counter.most_common(n))


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    tsv_entries = load_tsv_treebanks()
    print(f"Auditing {len(tsv_entries)} curated UD v2.19 Romance treebanks...")

    # Global accumulators
    # 1. MWT vocabulary: (lang, tb_id, mwt_lower, sub_forms_lower, sub_lemmas_lower, sub_upos) -> count
    mwt_vocab_tb = Counter()
    mwt_vocab_lang = Counter()
    mwt_adp_lang = Counter()      # (lang, sub_upos, sub_lemmas_lower, mwt_lower, sub_forms_lower) -> count
    mwt_upos_by_tb = defaultdict(Counter)
    mwt_upos_by_lang = defaultdict(Counter)
    tb_totals = {}

    # 2. Words containing punctuation (upos != PUNCT)
    wpunct_cat_tb = defaultdict(Counter)
    wpunct_upos_tb = defaultdict(Counter)
    wpunct_ex_lang = defaultdict(lambda: defaultdict(Counter))  # lang -> punct_cat -> Counter(form/upos)
    wpunct_ex_tb = defaultdict(lambda: defaultdict(Counter))

    # 3. Apostrophe splitting
    apos_cat_tb = defaultdict(Counter)
    apos_ex_lang = defaultdict(lambda: defaultdict(Counter))
    apos_ex_tb = defaultdict(lambda: defaultdict(Counter))

    # 4. Hyphen splitting
    hyph_cat_tb = defaultdict(Counter)
    hyph_ex_lang = defaultdict(lambda: defaultdict(Counter))
    hyph_ex_tb = defaultdict(lambda: defaultdict(Counter))

    # 5. Compounds
    comp_stats_tb = defaultdict(Counter)
    comp_ex_lang = defaultdict(lambda: defaultdict(Counter))
    comp_ex_tb = defaultdict(lambda: defaultdict(Counter))

    # 6. Sentence splitting
    sent_stats_tb = {}
    sent_ex_tb = defaultdict(lambda: defaultdict(list))

    for idx, (code, tb_short, repo, url) in enumerate(tsv_entries, 1):
        tb_id = f"{code}-{tb_short}"
        repo_path = os.path.join(TB_DIR, repo)
        n_sents = 0
        n_words = 0
        n_mwts = 0
        sent_lens = []
        end_punct_counts = Counter()
        internal_term_sents = 0
        internal_colon_sents = 0
        internal_semi_sents = 0
        lower_start_sents = 0
        multi_root_sents = 0
        parataxis_edges = 0
        has_newdoc = 0
        has_newpar = 0
        words_with_spaces = 0
        words_with_spaces_ex = Counter()

        for comments, mwts, tokens in iter_sentences(repo_path):
            n_sents += 1
            n_words += len(tokens)
            sent_lens.append(len(tokens))

            for c in comments:
                if c.startswith("# newdoc"):
                    has_newdoc += 1
                elif c.startswith("# newpar"):
                    has_newpar += 1

            tok_by_id = {t["id"]: t for t in tokens}
            mwt_member_ids = set()
            mwt_by_start = {}
            for a, b, mform, mmisc in mwts:
                mwt_by_start[a] = (a, b, mform, mmisc)
                for tid in range(a, b + 1):
                    mwt_member_ids.add(tid)

            # ---- 1. MWTs (plus apostrophe / hyphen / compound inside MWTs) ----
            for a, b, mform, mmisc in mwts:
                n_mwts += 1
                subs = [tok_by_id[tid] for tid in range(a, b + 1) if tid in tok_by_id]
                if not subs:
                    continue
                sub_forms = "+".join(s["form"].lower() for s in subs)
                sub_forms_raw = " + ".join(s["form"] for s in subs)
                sub_lemmas = "+".join(s["lemma"].lower() for s in subs)
                sub_upos = "+".join(s["upos"] for s in subs)
                mlow = mform.lower()

                mwt_vocab_tb[(code, tb_id, mlow, sub_forms, sub_lemmas, sub_upos)] += 1
                mwt_vocab_lang[(code, mlow, sub_forms, sub_lemmas, sub_upos)] += 1
                mwt_upos_by_tb[tb_id][sub_upos] += 1
                mwt_upos_by_lang[code][sub_upos] += 1

                if "ADP" in [s["upos"] for s in subs]:
                    mwt_adp_lang[(code, sub_upos, sub_lemmas, mlow, sub_forms)] += 1

                # Apostrophe inside MWT
                m_has_apos = any(ch in APOS_CHARS for ch in mform)
                subs_have_apos = [any(ch in APOS_CHARS for ch in s["form"]) for s in subs]
                if m_has_apos:
                    if any(s["form"] in APOS_CHARS for s in subs):
                        cat = "mwt_standalone"
                    elif any(subs_have_apos):
                        # Check where the apostrophe ended up relative to split
                        apos_pos = [i for i, fl in enumerate(subs_have_apos) if fl]
                        # Check if at end of a subtoken or start of a subtoken
                        ends_with_apos = any(subs[i]["form"][-1] in APOS_CHARS for i in apos_pos)
                        starts_with_apos = any(subs[i]["form"][0] in APOS_CHARS for i in apos_pos)
                        if ends_with_apos and not starts_with_apos:
                            cat = "mwt_left_kept"
                        elif starts_with_apos and not ends_with_apos:
                            cat = "mwt_right_kept"
                        else:
                            cat = "mwt_both_or_internal"
                    else:
                        cat = "mwt_elided"
                    ex_str = f"{mform} -> {sub_forms_raw}"
                    apos_cat_tb[tb_id][cat] += 1
                    apos_ex_lang[code][cat][ex_str] += 1
                    apos_ex_tb[tb_id][cat][ex_str] += 1
                elif any(subs_have_apos):
                    # Synthetic apostrophe introduced in MWT expansion (e.g., dell' -> di + l' covered above, what about no apos in surface?)
                    ex_str = f"{mform} -> {sub_forms_raw}"
                    apos_cat_tb[tb_id]["mwt_synthetic_apos"] += 1
                    apos_ex_lang[code]["mwt_synthetic_apos"][ex_str] += 1
                    apos_ex_tb[tb_id]["mwt_synthetic_apos"][ex_str] += 1

                # Hyphen inside MWT
                m_has_hyph = any(ch in HYPHEN_CHARS for ch in mform)
                subs_have_hyph = [any(ch in HYPHEN_CHARS for ch in s["form"]) for s in subs]
                if m_has_hyph:
                    if any(s["form"] in HYPHEN_CHARS for s in subs):
                        cat = "mwt_hyphen_standalone"
                    elif any(subs_have_hyph):
                        h_pos = [i for i, fl in enumerate(subs_have_hyph) if fl]
                        ends_h = any(subs[i]["form"][-1] in HYPHEN_CHARS for i in h_pos)
                        starts_h = any(subs[i]["form"][0] in HYPHEN_CHARS for i in h_pos)
                        if starts_h and not ends_h:
                            cat = "mwt_hyphen_right"
                        elif ends_h and not starts_h:
                            cat = "mwt_hyphen_left"
                        else:
                            cat = "mwt_hyphen_both_or_internal"
                    else:
                        cat = "mwt_hyphen_removed"
                    ex_str = f"{mform} -> {sub_forms_raw} [{sub_upos}]"
                    hyph_cat_tb[tb_id][cat] += 1
                    hyph_ex_lang[code][cat][ex_str] += 1
                    hyph_ex_tb[tb_id][cat][ex_str] += 1

                    # Check if this hyphenated MWT is a lexical compound (not VERB+PRON / ADP+DET / PRON+VERB / AUX+PRON)
                    upos_set = {s["upos"] for s in subs}
                    if not ({"PRON"} & upos_set and ({"VERB", "AUX"} & upos_set)) and not (
                        subs[0]["upos"] == "ADP" and len(subs) == 2 and subs[1]["upos"] in {"DET", "PRON", "ADV"}
                    ):
                        comp_stats_tb[tb_id]["mwt_hyphen_nonclitic"] += 1
                        ex_c = f"{mform} -> {sub_forms_raw} [{sub_upos}] ({'/'.join(s['deprel'] for s in subs)})"
                        comp_ex_lang[code]["mwt_hyphen_nonclitic"][ex_c] += 1
                        comp_ex_tb[tb_id]["mwt_hyphen_nonclitic"][ex_c] += 1
                elif any(subs_have_hyph):
                    # Synthetic hyphen introduced in subtoken forms (e.g., Old Occitan del -> de- + -lo)
                    ex_str = f"{mform} -> {sub_forms_raw} [{sub_upos}]"
                    hyph_cat_tb[tb_id]["mwt_synthetic_hyphen"] += 1
                    hyph_ex_lang[code]["mwt_synthetic_hyphen"][ex_str] += 1
                    hyph_ex_tb[tb_id]["mwt_synthetic_hyphen"][ex_str] += 1

            # ---- 2, 3, 4, 5: Token-level inspection ----
            roots_in_sent = 0
            for i, tok in enumerate(tokens):
                form = tok["form"]
                upos = tok["upos"]
                deprel = tok["deprel"]
                prev_tok = tokens[i - 1] if i > 0 else None
                next_tok = tokens[i + 1] if i + 1 < len(tokens) else None

                if deprel == "root":
                    roots_in_sent += 1
                if deprel == "parataxis" or deprel.startswith("parataxis:"):
                    parataxis_edges += 1

                if " " in form:
                    words_with_spaces += 1
                    words_with_spaces_ex[f"{form} [{upos}]"] += 1

                # 2. Words containing punctuation (upos != PUNCT)
                if upos != "PUNCT":
                    pchars = punct_chars_in(form)
                    if pchars:
                        wpunct_cat_tb[tb_id]["total_tokens"] += 1
                        wpunct_upos_tb[tb_id][upos] += 1
                        cats_seen = set()
                        for ch in pchars:
                            pc = classify_punct_char(ch)
                            cats_seen.add(pc)
                        for pc in cats_seen:
                            wpunct_cat_tb[tb_id][pc] += 1
                            wpunct_ex_lang[code][pc][f"{form} [{upos}]"] += 1
                            wpunct_ex_tb[tb_id][pc][f"{form} [{upos}]"] += 1

                # 3. Non-MWT apostrophe splitting
                in_mwt = tok["id"] in mwt_member_ids
                if not in_mwt:
                    if form in APOS_CHARS:
                        # Standalone apostrophe token
                        prev_ns = prev_tok["no_space"] if prev_tok else False
                        this_ns = tok["no_space"]
                        if prev_tok and next_tok and prev_ns and this_ns:
                            cat = "standalone_between_words"
                            ex = f"{prev_tok['form']} + {form} + {next_tok['form']}"
                            apos_cat_tb[tb_id][cat] += 1
                            apos_ex_lang[code][cat][ex] += 1
                            apos_ex_tb[tb_id][cat][ex] += 1
                        elif prev_tok and prev_ns and prev_tok["upos"] != "PUNCT":
                            cat = "standalone_after_word"
                            ex = f"{prev_tok['form']} + {form}"
                            apos_cat_tb[tb_id][cat] += 1
                            apos_ex_lang[code][cat][ex] += 1
                            apos_ex_tb[tb_id][cat][ex] += 1
                        elif next_tok and this_ns and next_tok["upos"] != "PUNCT":
                            cat = "standalone_before_word"
                            ex = f"{form} + {next_tok['form']}"
                            apos_cat_tb[tb_id][cat] += 1
                            apos_ex_lang[code][cat][ex] += 1
                            apos_ex_tb[tb_id][cat][ex] += 1
                    elif upos != "PUNCT" and any(ch in APOS_CHARS for ch in form):
                        # Non-MWT word containing apostrophe
                        starts_a = form[0] in APOS_CHARS
                        ends_a = form[-1] in APOS_CHARS
                        inner_a = any(ch in APOS_CHARS for ch in form[1:-1]) if len(form) > 2 else False
                        if ends_a and next_tok and tok["no_space"] and next_tok["upos"] != "PUNCT":
                            cat = "left_attached_split"
                            ex = f"{form} + {next_tok['form']}"
                        elif starts_a and prev_tok and prev_tok["no_space"] and prev_tok["upos"] != "PUNCT":
                            cat = "right_attached_split"
                            ex = f"{prev_tok['form']} + {form}"
                        elif inner_a:
                            cat = "word_internal_unsplit"
                            ex = f"{form} [{upos}]"
                        elif ends_a:
                            cat = "word_final_apocope"
                            ex = f"{form} [{upos}]"
                        elif starts_a:
                            cat = "word_initial_apheresis"
                            ex = f"{form} [{upos}]"
                        else:
                            cat = "other_apos"
                            ex = f"{form} [{upos}]"
                        apos_cat_tb[tb_id][cat] += 1
                        apos_ex_lang[code][cat][ex] += 1
                        apos_ex_tb[tb_id][cat][ex] += 1

                    # 4. Non-MWT hyphen splitting
                    if form in HYPHEN_CHARS:
                        prev_ns = prev_tok["no_space"] if prev_tok else False
                        this_ns = tok["no_space"]
                        if prev_tok and next_tok and prev_ns and this_ns and prev_tok["upos"] != "PUNCT" and next_tok["upos"] != "PUNCT":
                            cat = "standalone_joined"
                            ex = f"{prev_tok['form']} + {form} + {next_tok['form']} [{prev_tok['upos']}+{next_tok['upos']}]"
                            hyph_cat_tb[tb_id][cat] += 1
                            hyph_ex_lang[code][cat][ex] += 1
                            hyph_ex_tb[tb_id][cat][ex] += 1
                            # Also check if compound-like (non-clitic)
                            if not (prev_tok["upos"] in {"VERB", "AUX"} and next_tok["upos"] == "PRON") and not (
                                prev_tok["upos"] == "PRON" and next_tok["upos"] in {"VERB", "AUX"}
                            ):
                                comp_stats_tb[tb_id]["hyphen_split_nonclitic_standalone"] += 1
                                comp_ex_lang[code]["hyphen_split_nonclitic_standalone"][
                                    f"{prev_tok['form']}-{next_tok['form']} [{prev_tok['upos']}+{next_tok['upos']}] ({prev_tok['deprel']}/{next_tok['deprel']})"
                                ] += 1
                    elif upos != "PUNCT" and any(ch in HYPHEN_CHARS for ch in form):
                        starts_h = form[0] in HYPHEN_CHARS
                        ends_h = form[-1] in HYPHEN_CHARS
                        inner_h = any(ch in HYPHEN_CHARS for ch in form[1:-1]) if len(form) > 2 else False
                        if starts_h and prev_tok and prev_tok["no_space"] and prev_tok["upos"] != "PUNCT":
                            cat = "right_attached_split"
                            ex = f"{prev_tok['form']} + {form} [{prev_tok['upos']}+{upos}]"
                        elif ends_h and next_tok and tok["no_space"] and next_tok["upos"] != "PUNCT":
                            cat = "left_attached_split"
                            ex = f"{form} + {next_tok['form']} [{upos}+{next_tok['upos']}]"
                        elif inner_h:
                            cat = "word_internal_unsplit"
                            ex = f"{form} [{upos}]"
                            # Count lexical unsplit hyphenated compounds (excluding pure NUM ranges like 10-20)
                            if upos in {"NOUN", "ADJ", "PROPN", "VERB", "ADV"} and any(c.isalpha() for c in form):
                                comp_stats_tb[tb_id]["unsplit_hyphen_lexical"] += 1
                                comp_ex_lang[code]["unsplit_hyphen_lexical"][f"{form} [{upos}]"] += 1
                                comp_ex_tb[tb_id]["unsplit_hyphen_lexical"][f"{form} [{upos}]"] += 1
                        elif ends_h:
                            cat = "word_final_hyphen"
                            ex = f"{form} [{upos}]"
                        elif starts_h:
                            cat = "word_initial_hyphen"
                            ex = f"{form} [{upos}]"
                        else:
                            cat = "other_hyphen"
                            ex = f"{form} [{upos}]"
                        hyph_cat_tb[tb_id][cat] += 1
                        hyph_ex_lang[code][cat][ex] += 1
                        hyph_ex_tb[tb_id][cat][ex] += 1

                # 5. `compound` / `compound:*` dependency relations
                if deprel == "compound" or deprel.startswith("compound:"):
                    head_tok = tok_by_id.get(tok["head"])
                    comp_stats_tb[tb_id]["deprel_compound_total"] += 1
                    comp_stats_tb[tb_id][f"deprel_{deprel}"] += 1
                    if head_tok:
                        # Determine separator between head and dep
                        lo_id, hi_id = sorted([tok["id"], head_tok["id"]])
                        between = [tok_by_id[k] for k in range(lo_id, hi_id + 1) if k in tok_by_id]
                        same_mwt = (tok["id"] in mwt_member_ids and head_tok["id"] in mwt_member_ids and abs(tok["id"] - head_tok["id"]) <= 2)
                        has_mid_hyph = any(b["form"] in HYPHEN_CHARS for b in between[1:-1])
                        attached_hyph = any(b["form"].startswith("-") or b["form"].endswith("-") for b in (tok, head_tok))
                        if same_mwt:
                            subcat = "compound_rel_in_mwt"
                        elif has_mid_hyph or attached_hyph:
                            subcat = "compound_rel_with_hyphen"
                        else:
                            subcat = "compound_rel_space_separated"
                        comp_stats_tb[tb_id][subcat] += 1
                        pair_str = f"{head_tok['form']} ({head_tok['upos']}) <-[{deprel}]- {form} ({upos})"
                        comp_ex_lang[code][subcat][pair_str] += 1
                        comp_ex_tb[tb_id][subcat][pair_str] += 1

            # ---- 6. Sentence splitting signals ----
            if roots_in_sent != 1:
                multi_root_sents += 1

            # Final token / final punctuation
            last_tok = tokens[-1]
            # Look at last token; if closing quote/paren, also inspect penultimate
            eff_last = last_tok
            if last_tok["form"] in {'"', "»", "”", "'", "’", ")", "]", "—", "–"} and len(tokens) > 1:
                eff_last = tokens[-2]
            lf = eff_last["form"]
            if eff_last["upos"] != "PUNCT":
                end_punct_counts["NO_PUNCT"] += 1
            elif lf in {".", "…", "..."}:
                end_punct_counts["period_or_ellipsis"] += 1
            elif lf in {"?", "!"}:
                end_punct_counts["quest_or_excl"] += 1
            elif lf == ":":
                end_punct_counts["colon"] += 1
            elif lf == ";":
                end_punct_counts["semicolon"] += 1
            elif lf == ",":
                end_punct_counts["comma"] += 1
            else:
                end_punct_counts["other_punct"] += 1

            # Sentence-internal terminal punctuation (. ? ! ...), colon, semicolon
            # Exclude final 2 tokens (to allow ." or .) )
            inner_slice = tokens[:-2] if len(tokens) > 2 else []
            has_int_term = False
            has_int_colon = False
            has_int_semi = False
            for t in inner_slice:
                if t["upos"] == "PUNCT":
                    if t["form"] in {".", "?", "!", "...", "…"}:
                        has_int_term = True
                    elif t["form"] == ":":
                        has_int_colon = True
                    elif t["form"] == ";":
                        has_int_semi = True
            if has_int_term:
                internal_term_sents += 1
                if len(sent_ex_tb[tb_id]["internal_term"]) < 3:
                    sent_text = " ".join(t["form"] for t in tokens[:25]) + (" ..." if len(tokens) > 25 else "")
                    sent_ex_tb[tb_id]["internal_term"].append(sent_text)
            if has_int_colon:
                internal_colon_sents += 1
            if has_int_semi:
                internal_semi_sents += 1

            # First alphabetic token starts with lowercase?
            for t in tokens:
                alpha = [c for c in t["form"] if c.isalpha()]
                if alpha:
                    if alpha[0].islower():
                        lower_start_sents += 1
                    break

        tb_totals[tb_id] = {
            "code": code,
            "tb_short": tb_short,
            "repo": repo,
            "sents": n_sents,
            "words": n_words,
            "mwts": n_mwts,
            "words_with_spaces": words_with_spaces,
            "words_with_spaces_ex": top_fmt(words_with_spaces_ex, 5),
        }

        sent_lens_sorted = sorted(sent_lens)
        p95 = sent_lens_sorted[int(0.95 * (len(sent_lens_sorted) - 1))] if sent_lens_sorted else 0
        sent_stats_tb[tb_id] = {
            "code": code,
            "treebank": tb_id,
            "sents": n_sents,
            "words": n_words,
            "mean_len": round(n_words / n_sents, 1) if n_sents else 0,
            "median_len": statistics.median(sent_lens_sorted) if sent_lens_sorted else 0,
            "p95_len": p95,
            "max_len": max(sent_lens_sorted) if sent_lens_sorted else 0,
            "pct_len_1": round(100 * sum(1 for x in sent_lens if x == 1) / n_sents, 2) if n_sents else 0,
            "pct_len_gt80": round(100 * sum(1 for x in sent_lens if x > 80) / n_sents, 2) if n_sents else 0,
            "pct_end_period": round(100 * end_punct_counts["period_or_ellipsis"] / n_sents, 1) if n_sents else 0,
            "pct_end_qe": round(100 * end_punct_counts["quest_or_excl"] / n_sents, 1) if n_sents else 0,
            "pct_end_colon": round(100 * end_punct_counts["colon"] / n_sents, 2) if n_sents else 0,
            "pct_end_semi": round(100 * end_punct_counts["semicolon"] / n_sents, 2) if n_sents else 0,
            "pct_end_comma": round(100 * end_punct_counts["comma"] / n_sents, 2) if n_sents else 0,
            "pct_end_nopunct": round(100 * end_punct_counts["NO_PUNCT"] / n_sents, 1) if n_sents else 0,
            "pct_int_term": round(100 * internal_term_sents / n_sents, 2) if n_sents else 0,
            "pct_int_colon": round(100 * internal_colon_sents / n_sents, 1) if n_sents else 0,
            "pct_int_semi": round(100 * internal_semi_sents / n_sents, 1) if n_sents else 0,
            "pct_lower_start": round(100 * lower_start_sents / n_sents, 1) if n_sents else 0,
            "parataxis_per_100s": round(100 * parataxis_edges / n_sents, 1) if n_sents else 0,
            "newdoc_count": has_newdoc,
            "newpar_count": has_newpar,
            "multi_root": multi_root_sents,
        }

        if idx % 10 == 0 or idx == len(tsv_entries):
            print(f"  processed {idx}/{len(tsv_entries)} ({tb_id})...", flush=True)

    # =========================================================================
    # Write machine-readable outputs to data/tokenization-audit/
    # =========================================================================

    # 1a. Full MWT vocabulary (language-level)
    with open(os.path.join(OUT_DIR, "mwt_full_vocabulary_by_lang.tsv"), "w", encoding="utf8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["lang", "mwt_form", "sub_forms", "sub_lemmas", "sub_upos", "has_adp", "count"])
        for (lang, mlow, sf, sl, su), cnt in sorted(
            mwt_vocab_lang.items(), key=lambda x: (LANG_ORDER.index(x[0][0]), -x[1], x[0][1])
        ):
            w.writerow([lang, mlow, sf, sl, su, "yes" if "ADP" in su.split("+") else "no", cnt])

    # 1b. Full MWT vocabulary (treebank-level)
    with open(os.path.join(OUT_DIR, "mwt_full_vocabulary_by_tb.tsv"), "w", encoding="utf8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["lang", "treebank", "mwt_form", "sub_forms", "sub_lemmas", "sub_upos", "has_adp", "count"])
        for (lang, tb_id, mlow, sf, sl, su), cnt in sorted(
            mwt_vocab_tb.items(), key=lambda x: (LANG_ORDER.index(x[0][0]), x[0][1], -x[1], x[0][2])
        ):
            w.writerow([lang, tb_id, mlow, sf, sl, su, "yes" if "ADP" in su.split("+") else "no", cnt])

    # 1c. All ADP MWT combinations (language-level)
    with open(os.path.join(OUT_DIR, "mwt_adp_combinations.tsv"), "w", encoding="utf8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["lang", "sub_upos", "sub_lemmas", "mwt_form", "sub_forms", "count"])
        for (lang, su, sl, mlow, sf), cnt in sorted(
            mwt_adp_lang.items(), key=lambda x: (LANG_ORDER.index(x[0][0]), -x[1], x[0][3])
        ):
            w.writerow([lang, su, sl, mlow, sf, cnt])

    # 1d. MWT UPOS pattern summary per treebank
    all_upos_pats = [p for p, _ in sum(mwt_upos_by_lang.values(), Counter()).most_common(20)]
    with open(os.path.join(OUT_DIR, "mwt_summary_by_tb.csv"), "w", encoding="utf8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lang", "treebank", "words", "total_mwts", "unique_mwt_types", "adp_mwts", "top_upos_patterns"])
        for code, tb_short, repo, _ in tsv_entries:
            tb_id = f"{code}-{tb_short}"
            utypes = sum(1 for (l, t, *_) in mwt_vocab_tb if t == tb_id)
            adp_c = sum(cnt for pat, cnt in mwt_upos_by_tb[tb_id].items() if "ADP" in pat.split("+"))
            w.writerow([
                code, tb_id, tb_totals[tb_id]["words"], tb_totals[tb_id]["mwts"],
                utypes, adp_c, top_fmt(mwt_upos_by_tb[tb_id], 8)
            ])

    # 2. Words containing punctuation
    pcats = ["total_tokens", "apostrophe", "hyphen", "period", "comma", "slash", "colon", "middle_dot", "bracket", "quote", "excl_quest", "dash", "underscore", "other_punct"]
    with open(os.path.join(OUT_DIR, "words_with_punctuation.csv"), "w", encoding="utf8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lang", "treebank", "words"] + pcats + ["top_upos", "words_with_spaces", "space_examples"])
        for code, tb_short, repo, _ in tsv_entries:
            tb_id = f"{code}-{tb_short}"
            c = wpunct_cat_tb[tb_id]
            w.writerow(
                [code, tb_id, tb_totals[tb_id]["words"]]
                + [c[k] for k in pcats]
                + [top_fmt(wpunct_upos_tb[tb_id], 6), tb_totals[tb_id]["words_with_spaces"], tb_totals[tb_id]["words_with_spaces_ex"]]
            )

    # 3. Apostrophe splitting
    acats = [
        "left_attached_split", "right_attached_split",
        "standalone_between_words", "standalone_after_word", "standalone_before_word",
        "mwt_left_kept", "mwt_right_kept", "mwt_elided", "mwt_standalone", "mwt_both_or_internal", "mwt_synthetic_apos",
        "word_internal_unsplit", "word_final_apocope", "word_initial_apheresis"
    ]
    with open(os.path.join(OUT_DIR, "apostrophe_splitting.csv"), "w", encoding="utf8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lang", "treebank"] + acats)
        for code, tb_short, repo, _ in tsv_entries:
            tb_id = f"{code}-{tb_short}"
            c = apos_cat_tb[tb_id]
            w.writerow([code, tb_id] + [c[k] for k in acats])

    # 4. Hyphen splitting
    hcats = [
        "standalone_joined", "left_attached_split", "right_attached_split",
        "mwt_hyphen_removed", "mwt_hyphen_left", "mwt_hyphen_right", "mwt_hyphen_standalone",
        "mwt_hyphen_both_or_internal", "mwt_synthetic_hyphen",
        "word_internal_unsplit", "word_final_hyphen", "word_initial_hyphen"
    ]
    with open(os.path.join(OUT_DIR, "hyphen_splitting.csv"), "w", encoding="utf8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lang", "treebank"] + hcats)
        for code, tb_short, repo, _ in tsv_entries:
            tb_id = f"{code}-{tb_short}"
            c = hyph_cat_tb[tb_id]
            w.writerow([code, tb_id] + [c[k] for k in hcats])

    # 5. Compounds
    ccats = [
        "mwt_hyphen_nonclitic", "hyphen_split_nonclitic_standalone",
        "unsplit_hyphen_lexical", "deprel_compound_total",
        "compound_rel_in_mwt", "compound_rel_with_hyphen", "compound_rel_space_separated"
    ]
    with open(os.path.join(OUT_DIR, "compounds_audit.csv"), "w", encoding="utf8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["lang", "treebank"] + ccats + ["top_unsplit_examples", "top_mwt_nonclitic_examples", "top_compound_rel_examples"])
        for code, tb_short, repo, _ in tsv_entries:
            tb_id = f"{code}-{tb_short}"
            c = comp_stats_tb[tb_id]
            w.writerow(
                [code, tb_id]
                + [c[k] for k in ccats]
                + [
                    top_fmt(comp_ex_tb[tb_id]["unsplit_hyphen_lexical"], 6),
                    top_fmt(comp_ex_tb[tb_id]["mwt_hyphen_nonclitic"], 6),
                    top_fmt(comp_ex_tb[tb_id]["compound_rel_space_separated"] + comp_ex_tb[tb_id]["compound_rel_with_hyphen"] + comp_ex_tb[tb_id]["compound_rel_in_mwt"], 6),
                ]
            )

    # 6. Sentence splitting
    sfields = list(next(iter(sent_stats_tb.values())).keys())
    with open(os.path.join(OUT_DIR, "sentence_splitting.csv"), "w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=sfields)
        w.writeheader()
        for code, tb_short, repo, _ in tsv_entries:
            w.writerow(sent_stats_tb[f"{code}-{tb_short}"])

    # Save rich JSON digest for report generation
    digest = {
        "tb_totals": tb_totals,
        "mwt_upos_by_lang": {l: dict(mwt_upos_by_lang[l].most_common(25)) for l in LANG_ORDER},
        "mwt_adp_summary_by_lang": {},
        "wpunct_examples_by_lang": {
            l: {pc: wpunct_ex_lang[l][pc].most_common(10) for pc in wpunct_ex_lang[l]}
            for l in LANG_ORDER
        },
        "apos_examples_by_lang": {
            l: {cat: apos_ex_lang[l][cat].most_common(10) for cat in apos_ex_lang[l]}
            for l in LANG_ORDER
        },
        "hyph_examples_by_lang": {
            l: {cat: hyph_ex_lang[l][cat].most_common(10) for cat in hyph_ex_lang[l]}
            for l in LANG_ORDER
        },
        "comp_examples_by_lang": {
            l: {cat: comp_ex_lang[l][cat].most_common(12) for cat in comp_ex_lang[l]}
            for l in LANG_ORDER
        },
        "sent_examples_by_tb": {k: dict(v) for k, v in sent_ex_tb.items()},
    }

    # Summarize ADP MWT combinations per language
    for l in LANG_ORDER:
        by_pat = defaultdict(Counter)
        by_lem = defaultdict(Counter)
        total_adp = 0
        unique_adp = 0
        for (lang, su, sl, mlow, sf), cnt in mwt_adp_lang.items():
            if lang != l:
                continue
            total_adp += cnt
            unique_adp += 1
            by_pat[su][f"{mlow}={sf}"] += cnt
            by_lem[su][sl] += cnt
        digest["mwt_adp_summary_by_lang"][l] = {
            "total": total_adp,
            "unique_triples": unique_adp,
            "patterns": {
                su: {
                    "count": sum(by_pat[su].values()),
                    "unique": len(by_pat[su]),
                    "top_forms": by_pat[su].most_common(12),
                    "top_lemmas": by_lem[su].most_common(10),
                }
                for su in sorted(by_pat, key=lambda x: -sum(by_pat[x].values()))
            },
        }

    with open(os.path.join(OUT_DIR, "audit_digest.json"), "w", encoding="utf8") as f:
        json.dump(digest, f, ensure_ascii=False, indent=2)

    print(f"Saved all audit outputs to {OUT_DIR}/")


if __name__ == "__main__":
    main()
