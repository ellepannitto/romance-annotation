#!/usr/bin/env python3
"""
Renders data/tokenization-audit/tokenization-report.md from the machine-readable
CSV/TSV/JSON outputs produced by scripts/audit_tokenization.py.
"""

import csv
import html as html_lib
import json
import os
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "tokenization-audit")
OUT_MD = os.path.join(D, "tokenization-report.md")
DOCS_AUDIT_DIR = os.path.join(ROOT, "docs", "ud-structure", "audits")
DOCS_OUT_MD = os.path.join(DOCS_AUDIT_DIR, "01-tokenization.md")
ISSUE_DRAFT_MD = os.path.join(D, "github-issue-draft.md")
GITHUB_BLOB = "https://github.com/ellepannitto/romance-annotation/blob/main"
GITHUB_TREE = "https://github.com/ellepannitto/romance-annotation/tree/main"

LANGS = ["ca", "es", "fr", "gl", "it", "pt", "ro", "lij", "oc", "sc", "scn", "fro", "frm", "pro"]
LANG_NAMES = {
    "ca": "Catalan", "es": "Spanish", "fr": "French", "gl": "Galician",
    "it": "Italian", "pt": "Portuguese", "ro": "Romanian", "lij": "Ligurian",
    "oc": "Occitan", "sc": "Sardinian", "scn": "Sicilian",
    "fro": "Old French", "frm": "Middle French", "pro": "Old Occitan",
}


def esc_md(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def fmt_ex(pairs, n=5):
    if not pairs:
        return "—"
    return ", ".join(f"`{esc_md(k)}` ({v:,})" for k, v in pairs[:n])


def main():
    digest = json.load(open(os.path.join(D, "audit_digest.json"), encoding="utf8"))
    tb_mwt = list(csv.DictReader(open(os.path.join(D, "mwt_summary_by_tb.csv"), encoding="utf8")))
    mwt_lang_rows = list(csv.DictReader(open(os.path.join(D, "mwt_full_vocabulary_by_lang.tsv"), encoding="utf8"), delimiter="\t"))
    wp_rows = list(csv.DictReader(open(os.path.join(D, "words_with_punctuation.csv"), encoding="utf8")))
    ap_rows = list(csv.DictReader(open(os.path.join(D, "apostrophe_splitting.csv"), encoding="utf8")))
    hy_rows = list(csv.DictReader(open(os.path.join(D, "hyphen_splitting.csv"), encoding="utf8")))
    co_rows = list(csv.DictReader(open(os.path.join(D, "compounds_audit.csv"), encoding="utf8")))
    ss_rows = list(csv.DictReader(open(os.path.join(D, "sentence_splitting.csv"), encoding="utf8")))

    tot_words = sum(int(r["words"]) for r in tb_mwt)
    tot_sents = sum(int(r["sents"]) for r in ss_rows)
    tot_mwts = sum(int(r["total_mwts"]) for r in tb_mwt)
    tot_adp_mwts = sum(int(r["adp_mwts"]) for r in tb_mwt)

    # Build exact uncapped MWT UPOS counts per language directly from mwt_full_vocabulary_by_lang.tsv
    upos_by_lang = defaultdict(Counter)
    upos_total = Counter()
    upos_examples = defaultdict(Counter)  # sub_upos -> Counter("lang: mwt=sub_forms")
    for r in mwt_lang_rows:
        l = r["lang"]
        su = r["sub_upos"]
        cnt = int(r["count"])
        upos_by_lang[l][su] += cnt
        upos_total[su] += cnt
        upos_examples[su][f"{l}: {r['mwt_form']}={r['sub_forms']}"] += cnt

    main_upos = [k for k, v in upos_total.most_common() if v >= 10]
    rare_upos = [k for k, v in upos_total.most_common() if v < 10]

    # Build Table 1.1 in both Markdown (for data/tokenization-audit/) and styled sticky HTML (for Docsify)
    md_t11 = [
        "| Lang | TBs w/ MWT | Total MWTs | Unique Types | MWTs w/ `ADP` | "
        + " | ".join(f"`{p}`" for p in main_upos)
        + " | Other (<10) |",
        "|---|---:|---:|---:|---:|" + "|".join("---:" for _ in main_upos) + "|---:|",
    ]

    esc = html_lib.escape
    html_t11 = [
        '<div class="ud-stats-wrap">',
        '<table class="ud-stats-table">',
        "<thead>",
        '<tr class="lang-row">',
        '<th class="col-feat">Language</th>',
        '<th class="lang-ud">TBs w/ MWT</th>',
        '<th class="lang-ud">Total MWTs</th>',
        '<th class="lang-ud">Unique Types</th>',
        '<th class="lang-ud lang-sep">MWTs w/ <code>ADP</code></th>',
    ]
    for i, p in enumerate(main_upos):
        sep = " lang-sep" if i == 0 else ""
        html_t11.append(f'<th class="lang-ud{sep}"><code>{esc(p)}</code></th>')
    html_t11.append('<th class="lang-ud lang-sep">Other (&lt;10)</th>')
    html_t11.append("</tr></thead><tbody>")

    grand_tbs_w = 0
    grand_tbs = 0
    grand_uniq = 0
    grand_other = 0
    for l in LANGS:
        rows = [r for r in tb_mwt if r["lang"] == l]
        tot = sum(int(r["total_mwts"]) for r in rows)
        adp = sum(int(r["adp_mwts"]) for r in rows)
        tbs_w = sum(1 for r in rows if int(r["total_mwts"]) > 0)
        uniq = sum(1 for r in mwt_lang_rows if r["lang"] == l)
        oth = sum(upos_by_lang[l][p] for p in rare_upos)
        grand_tbs_w += tbs_w
        grand_tbs += len(rows)
        grand_uniq += uniq
        grand_other += oth

        pat_vals = [upos_by_lang[l][p] for p in main_upos]
        md_t11.append(
            f"| **{LANG_NAMES[l]}** (`{l}`) | {tbs_w}/{len(rows)} | {tot:,} | {uniq:,} | {adp:,} | "
            + " | ".join(f"**{v:,}**" if v > 0 else "0" for v in pat_vals)
            + f" | {oth:,} |"
        )

        html_t11.append("<tr>")
        html_t11.append(f'<td class="col-feat lang-{l}"><strong>{esc(LANG_NAMES[l])}</strong> (<code>{l}</code>)</td>')
        html_t11.append(f'<td class="lang-{l}">{tbs_w}/{len(rows)}</td>')
        html_t11.append(f'<td class="lang-{l}"><strong>{tot:,}</strong></td>')
        html_t11.append(f'<td class="lang-{l}">{uniq:,}</td>')
        html_t11.append(f'<td class="lang-{l} lang-sep"><strong>{adp:,}</strong></td>')
        for i, v in enumerate(pat_vals):
            sep = " lang-sep" if i == 0 else ""
            cell = f"<strong>{v:,}</strong>" if v > 0 else '<span style="color:#94a3b8;">0</span>'
            html_t11.append(f'<td class="lang-{l}{sep}">{cell}</td>')
        oth_cell = f"<strong>{oth:,}</strong>" if oth > 0 else '<span style="color:#94a3b8;">0</span>'
        html_t11.append(f'<td class="lang-{l} lang-sep">{oth_cell}</td>')
        html_t11.append("</tr>")

    # Total row
    md_t11.append(
        f"| **Total (14 langs)** | **{grand_tbs_w}/{grand_tbs}** | **{tot_mwts:,}** | **{grand_uniq:,}** | **{tot_adp_mwts:,}** | "
        + " | ".join(f"**{upos_total[p]:,}**" for p in main_upos)
        + f" | **{grand_other:,}** |"
    )
    html_t11.append("<tr>")
    html_t11.append('<td class="col-feat lang-ud"><strong>Total (14 langs)</strong></td>')
    html_t11.append(f'<td class="lang-ud"><strong>{grand_tbs_w}/{grand_tbs}</strong></td>')
    html_t11.append(f'<td class="lang-ud"><strong>{tot_mwts:,}</strong></td>')
    html_t11.append(f'<td class="lang-ud"><strong>{grand_uniq:,}</strong></td>')
    html_t11.append(f'<td class="lang-ud lang-sep"><strong>{tot_adp_mwts:,}</strong></td>')
    for i, p in enumerate(main_upos):
        sep = " lang-sep" if i == 0 else ""
        html_t11.append(f'<td class="lang-ud{sep}"><strong>{upos_total[p]:,}</strong></td>')
    html_t11.append(f'<td class="lang-ud lang-sep"><strong>{grand_other:,}</strong></td>')
    html_t11.append("</tr></tbody></table></div>")

    rare_details = [
        "",
        '<details class="ud-texts-box">',
        f"<summary>Show the {len(rare_upos)} rare MWT UPOS combinations (&lt;10 occurrences each, {grand_other:,} MWTs total)</summary>",
        "",
        "| UPOS Combination | Total | Languages & Examples |",
        "|---|---:|---|",
    ]
    for p in rare_upos:
        ex_str = ", ".join(f"`{esc_md(k)}` ({v})" for k, v in upos_examples[p].most_common(4))
        rare_details.append(f"| `{p}` | {upos_total[p]} | {ex_str} |")
    rare_details += ["", "</details>"]

    lines = [
        "# 1.1. Tokenization & Sentence-Splitting — Empirical Audit (51 Treebanks, UD v2.19)",
        "",
        "[← Back to 1.1 Tokenization Docs](/ud-structure/01-tokenization) · "
        "[MWT Action Plan & Literature](/ud-structure/audits/01-tokenization-mwt-plan) · "
        "[Incubator Draft](/incubator/01-tokenization) · "
        f"[Raw Audit Folder on GitHub ↗]({GITHUB_TREE}/data/tokenization-audit)",
        "",
        f"Empirical audit of **{tot_sents:,} sentences** and **{tot_words:,} syntactic words** across all **51 curated Romance treebanks** (14 varieties, UD v2.19), generated by [`scripts/audit_tokenization.py`]({GITHUB_BLOB}/scripts/audit_tokenization.py).",
        "",
        "### Machine-Readable Full Exports (`data/tokenization-audit/`)",
        f"- [`mwt_full_vocabulary_by_lang.tsv`]({GITHUB_BLOB}/data/tokenization-audit/mwt_full_vocabulary_by_lang.tsv) — Full MWT vocabulary aggregated per language (10,676 unique entries: surface form, subtoken forms, lemmas, UPOS pattern, count)",
        f"- [`mwt_full_vocabulary_by_tb.tsv`]({GITHUB_BLOB}/data/tokenization-audit/mwt_full_vocabulary_by_tb.tsv) — Full MWT vocabulary broken down by individual treebank (13,045 entries across 51 treebanks)",
        f"- [`mwt_adp_combinations.tsv`]({GITHUB_BLOB}/data/tokenization-audit/mwt_adp_combinations.tsv) — Complete inventory of all 1,016 `ADP`-involving MWT triples across all 14 languages",
        f"- Per-treebank CSVs: [`mwt_summary_by_tb.csv`]({GITHUB_BLOB}/data/tokenization-audit/mwt_summary_by_tb.csv) · "
        f"[`words_with_punctuation.csv`]({GITHUB_BLOB}/data/tokenization-audit/words_with_punctuation.csv) · "
        f"[`apostrophe_splitting.csv`]({GITHUB_BLOB}/data/tokenization-audit/apostrophe_splitting.csv) · "
        f"[`hyphen_splitting.csv`]({GITHUB_BLOB}/data/tokenization-audit/hyphen_splitting.csv) · "
        f"[`compounds_audit.csv`]({GITHUB_BLOB}/data/tokenization-audit/compounds_audit.csv) · "
        f"[`sentence_splitting.csv`]({GITHUB_BLOB}/data/tokenization-audit/sentence_splitting.csv)",
        "",
        "---",
        "",
        "## 1. Multiword Tokens (MWTs) & All `ADP` Combinations",
        "",
        f"Across all 51 treebanks, there are **{tot_mwts:,} MWTs** ({tot_adp_mwts:,} involving `ADP`, i.e., **{100*tot_adp_mwts/tot_mwts:.1f}%** of all MWTs). **48/51 treebanks** use MWTs; only the **3 Romanian treebanks** (`ro-RRT`, `ro-SiMoNERo`, `ro-Nonstandard`) have 0 MWTs.",
        "",
        "### 1.1 Language-Level MWT Inventory (One Column per MWT UPOS Combination)",
        "",
        f"Columns show all **{len(main_upos)} MWT UPOS combinations** with ≥10 occurrences across the 51 treebanks (**{tot_mwts - grand_other:,} / {tot_mwts:,}** MWTs = **{100*(tot_mwts-grand_other)/tot_mwts:.2f}%**), ordered by total frequency, plus `Other (<10)` for the remaining {len(rare_upos)} rare/edge-case combinations (expandable below).",
        "",
        "__TABLE_1_1_PLACEHOLDER__",
    ] + rare_details

    lines += [
        "",
        "### 1.2 Complete Matrix of `ADP`-Involving MWT Combinations by Language",
        "",
        "Full unaggregated list in `mwt_adp_combinations.tsv`. Below is every UPOS pattern containing `ADP` observed in each language:",
        "",
        "| Lang | Total `ADP` MWTs | Distinct Triples | UPOS Pattern | Count | Unique Forms | Top Surface `form = sub1 + sub2` Examples |",
        "|---|---:|---:|---|---:|---:|---|",
    ]

    for l in LANGS:
        info = digest["mwt_adp_summary_by_lang"][l]
        if info["total"] == 0:
            lines.append(f"| **{LANG_NAMES[l]}** (`{l}`) | 0 | 0 | — | 0 | 0 | *(none)* |")
            continue
        first = True
        for pat, pinfo in info["patterns"].items():
            ex = ", ".join(f"`{esc_md(k)}` ({v:,})" for k, v in pinfo["top_forms"][:5])
            lcol = f"**{LANG_NAMES[l]}** (`{l}`)" if first else ""
            tcol = f"{info['total']:,}" if first else ""
            ucol = f"{info['unique_triples']:,}" if first else ""
            lines.append(f"| {lcol} | {tcol} | {ucol} | `{pat}` | {pinfo['count']:,} | {pinfo['unique']:,} | {ex} |")
            first = False

    lines += [
        "",
        "### 1.3 Key MWT & `ADP` Findings / Anomalies",
        "- **Trailing underscore bug in `pt-CINTIL`**: `pt-CINTIL` generates **32,116** ADP MWT subtokens with a spurious trailing underscore (`do -> de_ + o`, `no -> em_ + o`, `daí -> de_ + aí`, `noutros -> em_ + outros`), diverging from the other 9 Portuguese treebanks (`de + o`, `em + o`).",
        "- **Synthetic hyphens in `pro-CorAG`**: `pro-CorAG` introduces hyphens in **1,597** MWT expansions where no hyphen exists on the surface (`deu -> de- + -lo`, `au -> a- + -lo`, `deus -> de- + -los`), whereas `pro-CronOc` writes `del -> de + lo`.",
        "- **Scope divergence beyond `ADP+DET`**:",
        "  - `ca` & `es`: strictly `ADP+DET` (`del`, `al`, `dels`, `als`, `pel`, `pels`; plus 15 foreign/Galician/Catalan tokens in `es`).",
        "  - `fr` / `fro` / `frm`: `ADP+DET` (`du`, `des`, `au`, `aux`, `dudit`, `ou`/`el`) + `ADP+PRON` (`auquel`, `duquel`, `auxquels`, `desquieulx`); conditional splitting of partitive `du`/`des`.",
        "  - `pt` & `gl`: broadest `ADP` contraction scope — `ADP+DET`, `ADP+PRON` (`dele`, `disso`, `deles`, `nel`), `ADP+ADV` (`daí`, `daqui`, `dali`, `donde`), `ADP+NUM` (`dum`, `num` — UPOS clash with `DET`!), `ADP+ADJ` (`noutros`), `ADP+ADP` (`dentre`), `ADP+NOUN` (`d'água`), plus noisy MWTs (`nula -> em + ula`).",
        "  - `it`: `ADP+DET` (55,600) + Old Italian `PRON+ADP` (`meco=me+con`, `seco`, `teco`, `vosco`) and `ADP+DET+NOUN` (`dallato`).",
        "  - `scn`: splits both definite (`â`, `dû`, `ntô`) and indefinite (`ôn=a+nu`) articulated prepositions, plus `ADP+ADV` (`dunni`) and `ADP+NOUN` (`'ncapu`).",
        "  - `sc`: **0 `ADP+DET` MWTs** (only 8 verb+clitic MWTs); `ro`: **0 MWTs** (definite article is a suffix, clitic contractions are hyphen-split).",
        "- **Stale documentation**: `gl/tokenization.md`, `it/tokenization.md`, and `fro/index.md` still claim no MWTs / unsplit contractions despite 16,766 (`gl`), 59,841 (`it`), and 2,794 (`fro`) MWTs in UD v2.19.",
        "",
        "---",
        "",
        "## 2. Syntactic Words Containing Punctuation Marks (`upos != PUNCT`)",
        "",
        "Every non-`PUNCT` syntactic word containing at least one Unicode punctuation character (`P*`), broken down by punctuation type:",
        "",
        "| Lang | Words w/ Punct | % Words | Apostrophe | Hyphen | Period | Comma | Slash | Colon | Mid-dot | Other | Words w/ Space | Notable Non-Apos/Hyphen Examples |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]

    for l in LANGS:
        rows = [r for r in wp_rows if r["lang"] == l]
        words = sum(int(r["words"]) for r in rows)
        s = lambda k: sum(int(r[k]) for r in rows)
        tot = s("total_tokens")
        pct = 100 * tot / words if words else 0
        oth = s("bracket") + s("quote") + s("excl_quest") + s("dash") + s("underscore") + s("other_punct")
        sp = s("words_with_spaces")
        ex_bits = []
        for pc in ("period", "middle_dot", "slash", "colon", "bracket"):
            ex = digest["wpunct_examples_by_lang"][l].get(pc, [])[:2]
            if ex:
                ex_bits.append(", ".join(f"`{esc_md(k)}`" for k, _ in ex))
        ex_str = "; ".join(ex_bits[:4]) or "—"
        lines.append(
            f"| **{LANG_NAMES[l]}** (`{l}`) | {tot:,} | {pct:.2f}% | {s('apostrophe'):,} | {s('hyphen'):,} | "
            f"{s('period'):,} | {s('comma'):,} | {s('slash'):,} | {s('colon'):,} | {s('middle_dot'):,} | "
            f"{oth:,} | {sp:,} | {ex_str} |"
        )

    lines += [
        "",
        "### 2.1 Recap of Word-Internal Punctuation Categories",
        "- **Periods (`.`)**: abbreviations (`M.`, `art.`, `etc.`, `hab.`, `n.`, `nr.`, `a.C.`, `J.-C.`), European thousands separators (`3.000`, `10.000`), and medieval Roman numerals wrapped in dots (`.i.`, `.ii.`, `.XX.`, `.Ma.` in `fro`, `frm`, `pro`, `fr-ALTS`).",
        "- **Commas (`,`)**: decimal numerals (`2,5`, `19,30`).",
        "- **Middle dot (`·`)**: Catalan orthographic *ela geminada* (`col·laboració`, `instal·lacions`, 1,301 tokens) and Old French enclitic *point médian* (`·l`, `·s`, `·il`, 51 tokens).",
        "- **Slashes (`/`) & colons (`:`)**: dates (`29/09/73`), legal identifiers (`268/73`, `72/462/CEE`), times (`11:00`), `c/` & `e/ou` (`pt`), URLs (`http://t.co/...`), and emoticons (`:)`, `:-)` in social-media treebanks `it-PoSTWITA`, `it-TWITTIRO`, `pt-DANTEStocks`).",
        "- **Brackets (`[]`, `()`)**: philological editorial brackets in medieval/early-modern corpora (`[que]`, `aag[i]é`, `respo[n]dre`), gender-inclusive forms (`traité(e)`, `(in)cultura`), anonymization tags (`[TOWN_NAME]`), and unsplit list labels (`a)`, `1)`).",
        "- **Words with spaces**: concentrated in `fr` (260, mostly formatted numbers like `10 000`), rare in `es` (9), `gl` (1), `pt` (1).",
        "",
        "---",
        "",
        "## 3. Apostrophe Splitting: Where Does `'` Lie?",
        "",
        "### 3.1 Language-Level Distribution",
        "",
        "| Lang | Left-Attached Split (`l' + X`) | Right-Attached Split (`X + 'l`) | Standalone `'` Between Words | MWT Kept Left (`dell'->di+l'`) | MWT Kept Right | MWT Elided (`a'->a+il`) | Unsplit Internal (`aujourd'hui`) | Trailing `'` (Apocope or Missing `SpaceAfter=No`) | Leading `'` (Apheresis) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for l in LANGS:
        rows = [r for r in ap_rows if r["lang"] == l]
        s = lambda k: sum(int(r[k]) for r in rows)
        lines.append(
            f"| **{LANG_NAMES[l]}** (`{l}`) | {s('left_attached_split'):,} | {s('right_attached_split'):,} | "
            f"{s('standalone_between_words'):,} | {s('mwt_left_kept'):,} | {s('mwt_right_kept'):,} | "
            f"{s('mwt_elided'):,} | {s('word_internal_unsplit'):,} | {s('word_final_apocope'):,} | {s('word_initial_apheresis'):,} |"
        )

    lines += [
        "",
        "### 3.2 Recap & Key Divergences for Apostrophe Placement",
        "1. **Strong consensus on elision (proclitics) → LEFT attachment**: across `ca`, `fr`, `it`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro` (>82,000 tokens), when the left word loses a final vowel, the apostrophe stays on the **left token** (`l' + homme`, `d' + un`, `c' + est`, `qu' + il`, `s' + ha`, `s' + arte`).",
        "2. **Apheresis & enclitics → RIGHT attachment**: when the right word loses an initial vowel, `'` attaches to the **right token**: Sicilian `'na`, `'n`, `'nta`, `'un`; Sardinian `'e`, `'idda`; Old/modern Italian `'l`, `'n`, `'90`; Catalan `'n`, `'ls`, `'l`; Occitan enclitics `Que + 'm`, `se + 'n`, `que + 'u`, `que + 's`; Old Occitan `'l`, `'ls`, `'s`; English `'s` (`King + 's`).",
        "3. **Inconsistency inside MWTs containing `'`**:",
        "   - Modern `it` treebanks keep `'` on the second subtoken (`dell' -> di + l'`, 6,932), whereas `it-Old` **reconstructs/elides** `'` (`a' -> a + il`, `de' -> di + il`, 189) and occasionally splits `'` as a standalone token (`de' -> de + '`, 7).",
        "   - `ca-AnCora` mostly **elides** `'` in enclitic MWTs (`anar-se'n -> anar + se + ne`, `veure's -> veure + se`, 59), but keeps it in 3 cases (`interrompre's -> interrompre + 's`, `presentar-s' -> presentar + s'`).",
        "   - `pt` treats `d'água` **three different ways**: unsplit single token `d’água` (14), left-attached split `d' + água` (4), and elided MWT `d'água -> de + água` (2).",
        "   - `scn-STB` elides double apostrophe in MWTs (`d''u -> di + lu`) while leaving `d' + 'u` as adjacent non-MWTs (2).",
        "4. **Lexicalized unsplit exceptions**: `fr` keeps `aujourd'hui` (186), `l'on` (104), `c'est-à-dire` (78), `quelqu'un` (49) unsplit; `fro` keeps `l'en` (69) unsplit; `oc` keeps `pr'aquò` and `l'òm` unsplit; proper nouns (`d'Esquadra`, `D'Alema`, `Moody's`, `O'Brien`) vary widely.",
        "5. **Missing `SpaceAfter=No` metadata bug**: `it-MarkIT` (543/543), `fro-ALTM` (585/585), `frm-ALTM` (255/255), `pro-CronOc` (308/308), and `fr-ALTS` (566/1,231) omit `SpaceAfter=No` on trailing-apostrophe proclitics (`l'`, `d'`, `qu'`), causing them to reconstruct with a bogus space (`l' homme`).",
        "",
        "---",
        "",
        "## 4. Hyphen (`-`) Splitting: Where Does `-` Lie?",
        "",
        "### 4.1 Language-Level Distribution",
        "",
        "| Lang | Standalone `-` (`X + - + Y`) | Left-Attached (`X- + Y`) | Right-Attached (`X + -Y`) | MWT Hyphen Removed (`X-Y->X+Y`) | MWT Kept Right (`X-Y->X+-Y`) | MWT Standalone `-` | MWT Synthetic `-` (No Surface `-`) | Unsplit Internal (`X-Y`) | Dominant Pattern |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]

    dom_hyph = {
        "ca": "MWT removes `-` (verb+clitic); compounds unsplit",
        "es": "Compounds unsplit; rare standalone `-`",
        "fr": "Right-attached (`est + -ce`, `a + -t-il`); compounds unsplit",
        "gl": "MWT removes `-` (`se-lo -> ser + o`); compounds unsplit",
        "it": "Unsplit (`e-mail`) + standalone `-` (`2000 - 2006`, `PPE - DE`)",
        "pt": "**SPLIT WITHIN PT**: 9 TBs remove `-` in MWT; **`pt-CINTIL` keeps `-` on right (`Trata + -se`)**; compounds unsplit",
        "ro": "**Both left (`s- + a`, `într- + o`) & right (`să + -i`, `s + -au`)** — contradicts `ro/index.md`!",
        "lij": "MWT removes `-` (`a-o -> à + o`, `pe-o -> pe + o`)",
        "oc": "Right-attached (`daisha + -me`); compounds unsplit",
        "sc": "Mostly unsplit (`che-i`, `radio-batteria`)",
        "scn": "Unsplit (`ticchi-tacchi`)",
        "fro": "Unsplit (`Jesu-Crist`)",
        "frm": "Unsplit (`Saint-Pol`, `quatre-vingts`)",
        "pro": "**Synthetic `-` in MWT** (`deu -> de- + -lo`, `pro-CorAG` only); compounds unsplit",
    }

    for l in LANGS:
        rows = [r for r in hy_rows if r["lang"] == l]
        s = lambda k: sum(int(r[k]) for r in rows)
        lines.append(
            f"| **{LANG_NAMES[l]}** (`{l}`) | {s('standalone_joined'):,} | {s('left_attached_split'):,} | "
            f"{s('right_attached_split'):,} | {s('mwt_hyphen_removed'):,} | {s('mwt_hyphen_right'):,} | "
            f"{s('mwt_hyphen_standalone'):,} | {s('mwt_synthetic_hyphen'):,} | {s('word_internal_unsplit'):,} | {dom_hyph[l]} |"
        )

    lines += [
        "",
        "### 4.2 Intra-Language Clashes on `-` Placement",
        "- **Portuguese (`pt`)**: **9 treebanks** strip the hyphen in verb+clitic MWTs (`pode-se -> pode + se`, 3,574 tokens), while **`pt-CINTIL`** retains it on the right subtoken (`Trata-se -> Trata + -se`, 1,752 tokens).",
        "- **Romanian (`ro`)**: `romance-docs/ro/index.md` claims hyphens in `ne-am`, `v-ați` are tokenized as *separate punctuation tokens*, yet in reality **0%** of clitic hyphens are standalone `-`! Instead, Romanian attaches `-` to whichever clitic/preposition is phonologically bound: **left** (`s- + a`, `într- + o`, `dintr- + o` — 16,863) or **right** (`să + -i`, `să + -l`, `nu + -i` — 17,742), and `ro-Nonstandard` even alternates `s- + au` (1,082) vs. `s + -au` (707)!",
        "- **French (`fr`) vs. Catalan (`ca`) / Portuguese (`pt`) / Occitan (`oc`)**: `fr` (1,262: `est + -ce`, `a + -t-il`) and `oc` (46: `daisha + -me`) do NOT use MWTs and attach `-` to the **right** token, whereas `ca` (1,138) and 9/10 `pt` treebanks (3,574) use MWTs and **remove** `-` completely (`fer-ho -> fer + ho`, `pode-se -> pode + se`).",
        "- **Old Occitan (`pro`)**: `pro-CorAG` injects synthetic hyphens on *both* subtokens (`deu -> de- + -lo`, 1,597 cases), while `pro-CronOc` does not (`del -> de + lo`).",
        "",
        "---",
        "",
        "## 5. Compounds: Portuguese Docs vs. Pan-Romance Reality",
        "",
        "Portuguese documentation (`romance-docs/pt/index.md`) states: *\"compounds with hyphen should be annotated as MWT (multi-word tokens) and split into tokens without the hyphen. That is, `homen-aranha` becomes two tokens `homen` and `aranha`.\"*",
        "",
        "### 5.1 Cross-Romance Compound Comparison",
        "",
        "| Lang | Unsplit Hyphenated Lexical Words (`NOUN/ADJ/PROPN/VERB/ADV`) | Non-Clitic Hyphenated MWTs | Non-Clitic Standalone `-` Splits | Total `compound` Deprels | `compound` in MWT | `compound` w/ Hyphen | `compound` Space-Separated | Top Unsplit / `compound` Examples |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]

    for l in LANGS:
        rows = [r for r in co_rows if r["lang"] == l]
        s = lambda k: sum(int(r[k]) for r in rows)
        ex_u = fmt_ex(digest["comp_examples_by_lang"][l].get("unsplit_hyphen_lexical", []), 3)
        ex_c = fmt_ex(digest["comp_examples_by_lang"][l].get("compound_rel_space_separated", []), 2)
        ex = f"unsplit: {ex_u}" + (f" · `compound`: {ex_c}" if ex_c != "—" else "")
        lines.append(
            f"| **{LANG_NAMES[l]}** (`{l}`) | {s('unsplit_hyphen_lexical'):,} | {s('mwt_hyphen_nonclitic'):,} | "
            f"{s('hyphen_split_nonclitic_standalone'):,} | {s('deprel_compound_total'):,} | "
            f"{s('compound_rel_in_mwt'):,} | {s('compound_rel_with_hyphen'):,} | {s('compound_rel_space_separated'):,} | {ex} |"
        )

    lines += [
        "",
        "### 5.2 Per-Treebank Breakdown of Portuguese (All 10 Treebanks)",
        "",
        "| Portuguese Treebank | Unsplit Hyphenated Lexical Words | Non-Clitic Hyphen MWTs | Standalone `-` Splits | `compound` Deprels (`mwt` / `hyph` / `space`) | Actual Non-Clitic Hyphen MWTs Observed |",
        "|---|---:|---:|---:|---|---|",
    ]

    for r in co_rows:
        if r["lang"] != "pt":
            continue
        mwt_ex = esc_md(r["top_mwt_nonclitic_examples"]) or "—"
        c_str = f"{int(r['deprel_compound_total']):,} ({r['compound_rel_in_mwt']} / {r['compound_rel_with_hyphen']} / {r['compound_rel_space_separated']})"
        lines.append(
            f"| **`{r['treebank']}`** | {int(r['unsplit_hyphen_lexical']):,} | {int(r['mwt_hyphen_nonclitic']):,} | "
            f"{int(r['hyphen_split_nonclitic_standalone']):,} | {c_str} | {mwt_ex} |"
        )

    lines += [
        "",
        "### 5.3 Recap on Compounds",
        "- **Even Portuguese does NOT follow its own documented intent**: across all 10 Portuguese treebanks (1.68M words), there are **5,600 unsplit hyphenated lexical compounds** (`sexta-feira`, `segunda-feira`, `primeiro-ministro`, `quinta-feira`, etc.) versus **only ~10 genuine hyphenated lexical compounds split via MWT** (`além-Pirinéus`, `pré-64`, `recém-eleito`, `anti-estacionamento`, `ex-Requiem` in `pt-Bosque`; `norte-coreano`, `bem-sucedido` in `pt-PUD`; `norte-sul` in `pt-PetroGold`). Almost all other `mwt_hyphen_nonclitic` hits in `pt-GSD` (130) and `pt-Alienista` (6) are verb+clitic MWTs where `se` was tagged `PART` or `a` was tagged `ADP`!",
        "- **Pan-Romance consensus**: **zero** other Romance languages split hyphenated lexical compounds via MWT. All 13 other varieties keep them as single tokens (`États-Unis`, `peut-être`, `nord-americana`, `e-mail`, `într-adevăr`), with occasional standalone `-` splitting only for coordinative/appositive pairs or ranges (`costi - efficacia`, `ciencia - ficción`, `contrat - type`, `franco - monegasco`, `2000 - 2006`).",
        "- **Secondary issue**: `deprel=compound` itself is used almost exclusively for **space-separated** items (`Stati membri`, `forza lavoro`, `états membres`, `derechos humanos`, `any 2000`, `por cento`), with massive cross-language divergence in scope (`ca` 2,620, `it` 2,087, `es` 2,043 vs. `fr` 137, `pt` 408).",
        "",
        "---",
        "",
        "## 6. Sentence Splitting Across All 51 Treebanks",
        "",
        "| Treebank | Sents | Mean | Med | P95 | Max | %1w | %>80w | End `.`% | End `?!`% | End `:`% | End `;`% | NoPunct% | IntTerm% | LowStart% | `parataxis`/100s | `#newdoc` | `#newpar` |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for r in ss_rows:
        lines.append(
            f"| `{r['treebank']}` | {int(r['sents']):,} | {float(r['mean_len']):.1f} | {float(r['median_len']):.0f} | "
            f"{int(r['p95_len'])} | {int(r['max_len'])} | {float(r['pct_len_1']):.1f} | {float(r['pct_len_gt80']):.1f} | "
            f"{float(r['pct_end_period']):.1f} | {float(r['pct_end_qe']):.1f} | {float(r['pct_end_colon']):.1f} | "
            f"{float(r['pct_end_semi']):.1f} | {float(r['pct_end_nopunct']):.1f} | {float(r['pct_int_term']):.1f} | "
            f"{float(r['pct_lower_start']):.1f} | {float(r['parataxis_per_100s']):.1f} | {int(r['newdoc_count']):,} | {int(r['newpar_count']):,} |"
        )

    lines += [
        "",
        "### 6.1 Recap: Six Clashing Sentence-Splitting Regimes",
        "1. **Strict orthographic sentence (`.` / `?` / `!`)**: `ca-AnCora`, `es-AnCora`, `ro-SiMoNERo`, `pt-Porttinari`, `pt-PortJur` (legal texts: mean **50.5 words**, max **451 words**, 12.4% >80w), and all PUD treebanks.",
        "2. **Sub-sentence splitting on `:` and `;`**: explicitly endorsed in `it/tokenization.md` and widely applied in `it-ISDT` (5.4% `:`, 2.7% `;`), `it-MarkIT` (7.0% `:`, 4.6% `;`), `it-ParlaMint` (5.6% `:`, 4.0% `;`), `it-ParTUT` (3.3% `:`, 3.7% `;`), `fr-ParTUT` (2.5% `:`, 3.8% `;`), `sc-ContSar` (4.4% `:`, 5.9% `;`), and medieval corpora (`fro-ALTM` **16.6%** `;`, `pro-CorAG` **12.5%** `;`, `fro-PROFITEROLE` 8.4% `:`, 9.5% `;`, `frm-PROFITEROLE` 4.6% `:`, 9.0% `;`, `pro-CronOc` 8.4% `:`).",
        "3. **Clause-based splitting ignoring editorial punctuation**: `fro-PROFITEROLE` (documented in `fro/index.md` — 1 main clause per tree; mean 11.8 words, 30.9% lowercase starts, 7.4% no punct) and `frm-PROFITEROLE` (42.5% lowercase starts, 9.5% no punct).",
        "4. **Spoken / prosodic segmentation (3 mutually incompatible conventions)**:",
        "   - `it-KIParlaForest`: raw turns/utterances with **0% punctuation**, 100% lowercase starts, 16.8% 1-word utterances.",
        "   - `fr-ParisStories` & `fr-Rhapsodie`: macrosyntactic/prosodic units with **synthetic final `.`/`?`** (97–99% lowercase starts).",
        "   - `es-COSER`: orthographic spoken transcription with frequent internal `...` / `?` (10.6% internal terminal punct).",
        "5. **Whole-post / unsplit social-media trees**: `it-TWITTIRO` (**64.9%** internal `.`/`?`/`!`, **140.9** `parataxis`/100s), `it-PoSTWITA` (**41.3%** internal, **150.6** `parataxis`/100s), and `pt-DANTEStocks` (**46.5%** internal, **166.6** `parataxis`/100s) pack entire multi-sentence tweets into one tree rather than splitting sentences.",
        "6. **Direct speech, headings & list items**: literary/dialect corpora keep quoted speech with internal `!`/`?`/`.` inside one tree (`scn-STB` 16.4%, `it-Old` 8.9%, `pt-PPrincipe` 7.1%, `fr-PoitevinDIVITAL` 5.9%); news/technical corpora leave titles/list items unpunctuated (`pt-CINTIL` 23.9%, `fr-Sequoia` 18.3%, `pt-PetroGold` 14.9%, `pt-Bosque` 10.5%). Only **14/51** treebanks mark `# newdoc` and only **4/51** mark `# newpar`.",
        "",
    ]

    report_text = "\n".join(lines).replace("__TABLE_1_1_PLACEHOLDER__", "\n".join(md_t11))
    with open(OUT_MD, "w", encoding="utf8") as f:
        f.write(report_text)

    docs_lines = [
        ("\n".join(html_t11) if ln == "__TABLE_1_1_PLACEHOLDER__" else ln)
        for ln in lines
    ]
    if os.path.exists(ISSUE_DRAFT_MD):
        issue_md = open(ISSUE_DRAFT_MD, encoding="utf8").read().strip()
        # Demote h1/h2 inside details so sidebar TOC stays clean
        issue_md_nested = "\n".join(
            ("### " + ln[2:] if ln.startswith("# ") else ("#### " + ln[3:] if ln.startswith("## ") else ln))
            for ln in issue_md.splitlines()
        )
        docs_lines += [
            "---",
            "",
            "## 7. Team Discussion Issue Draft (Ready to Copy to GitHub)",
            "",
            f"Raw Markdown source on GitHub: [`data/tokenization-audit/github-issue-draft.md`]({GITHUB_BLOB}/data/tokenization-audit/github-issue-draft.md)",
            "",
            '<details class="ud-texts-box">',
            "<summary><strong>Expand GitHub Issue Draft — Tokenization Harmonization (6 Points)</strong></summary>",
            "",
            issue_md_nested,
            "",
            "</details>",
            "",
        ]

    os.makedirs(DOCS_AUDIT_DIR, exist_ok=True)
    with open(DOCS_OUT_MD, "w", encoding="utf8") as f:
        f.write("\n".join(docs_lines))
    print(f"Wrote {OUT_MD} ({len(lines)} lines) and {DOCS_OUT_MD} ({len(docs_lines)} lines).")


if __name__ == "__main__":
    main()
