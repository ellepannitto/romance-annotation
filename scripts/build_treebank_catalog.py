#!/usr/bin/env python3
"""
Builds the UD v2.19 Curated Treebanks Catalog (descriptions, metadata, and v2.19
dimensions) backed by an editable CSV:
  - docs/treebanks/treebanks_catalog.csv   (editable metadata + `notes` column!)
  - research/outputs/treebank_catalog_v219.csv
  - research/outputs/06_treebank_catalog_v219.md
  - docs/treebanks/README.md

When run with --refresh-stats (or when docs/treebanks/treebanks_catalog.csv does
not exist yet), syncs dimensions/metadata from treebanks_stats.json while
STRICTLY PRESERVING any manually edited `notes` (and any extra custom columns).
On normal runs, renders the "All 51 Curated Treebanks" table directly from
docs/treebanks/treebanks_catalog.csv.
"""

import csv
import json
import os
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
DOCS_TB_DIR = os.path.join(ROOT, "docs", "treebanks")
EDITABLE_CSV = os.path.join(DATA_DIR, "treebanks_catalog.csv")
GITHUB_BLOB = "https://github.com/ellepannitto/romance-annotation/blob/main"

BASE_COLS = [
    "language", "code", "treebank", "repo", "url", "maintainer",
    "since", "genre", "license", "sentences", "tokens", "words", "splits", "notes",
]


def fmt_splits(splits):
    order = ["train", "dev", "test"]
    parts = []
    for k in order:
        if k in splits:
            parts.append(f"{k}: {splits[k]['sentences']:,}")
    for k, v in splits.items():
        if k not in order:
            parts.append(f"{k}: {v['sentences']:,}")
    return " / ".join(parts)


def clean_md(text):
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def sync_editable_catalog_csv(tbs):
    """Create or refresh data/treebanks_catalog.csv while preserving `notes` and custom columns."""
    os.makedirs(DATA_DIR, exist_ok=True)
    base_set = set(BASE_COLS)
    existing = {}
    extra_cols = []

    if os.path.exists(EDITABLE_CSV):
        with open(EDITABLE_CSV, encoding="utf8", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames:
                extra_cols = [c for c in reader.fieldnames if c not in base_set]
            for r in reader:
                key = (r.get("code", "").strip(), r.get("treebank", "").strip())
                saved = {"notes": r.get("notes", "")}
                for ec in extra_cols:
                    saved[ec] = r.get(ec, "")
                existing[key] = saved

    fieldnames = BASE_COLS + extra_cols
    with open(EDITABLE_CSV, "w", encoding="utf8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for t in tbs:
            rm = t.get("readme", {})
            key = (t["code"], t["treebank"])
            saved = existing.get(key, {})
            row = {
                "language": t["language"],
                "code": t["code"],
                "treebank": t["treebank"],
                "repo": t["repo"],
                "url": t["url"],
                "maintainer": t.get("maintainer", ""),
                "since": rm.get("since", ""),
                "genre": rm.get("genre", ""),
                "license": rm.get("license", ""),
                "sentences": t["sentences"],
                "tokens": t["tokens"],
                "words": t["words"],
                "splits": fmt_splits(t.get("splits", {})),
                "notes": saved.get("notes", ""),
            }
            for ec in extra_cols:
                row[ec] = saved.get(ec, "")
            w.writerow(row)


def main():
    refresh_stats = "--refresh-stats" in sys.argv[1:]
    with open(os.path.join(DATA_DIR, "treebanks_stats.json"), encoding="utf8") as f:
        tbs = json.load(f)

    if refresh_stats or not os.path.exists(EDITABLE_CSV):
        sync_editable_catalog_csv(tbs)

    # Read editable CSV as the source of truth for the master table
    with open(EDITABLE_CSV, encoding="utf8", newline="") as f:
        reader = csv.DictReader(f)
        csv_fields = reader.fieldnames or BASE_COLS
        csv_rows = list(reader)

    extra_cols = [c for c in csv_fields if c not in set(BASE_COLS)]

    total_tbs = len(tbs)
    langs = sorted({t["code"] for t in tbs})
    total_sents = sum(t["sentences"] for t in tbs)
    total_tokens = sum(t["tokens"] for t in tbs)
    total_words = sum(t["words"] for t in tbs)
    total_mwts = sum(t["mwts"] for t in tbs)

    notes_by_key = {(r.get("code", ""), r.get("treebank", "")): r.get("notes", "") for r in csv_rows}

    # 2. Write Markdown Catalog
    lines = [
        "# Curated Romance Treebanks Catalog (UD v2.19)",
        "",
        f"Complete catalog of the **{total_tbs} curated Romance treebanks** listed in [`treebank-list.tsv`]({GITHUB_BLOB}/treebank-list.tsv) across **{len(langs)} Romance varieties**, with official descriptions, genres, licenses, annotation provenance, and exact corpus dimensions updated to **Universal Dependencies v2.19** (November 2026).",
        "",
        "## Corpus Totals (UD v2.19)",
        "",
        "| Metric | Total (51 Curated Treebanks) |",
        "|---|---:|",
        f"| **Languages / Varieties** | **{len(langs)}** |",
        f"| **Treebanks** | **{total_tbs}** |",
        f"| **Sentences** | **{total_sents:,}** |",
        f"| **Surface Tokens** | **{total_tokens:,}** |",
        f"| **Syntactic Words** | **{total_words:,}** |",
        f"| **Multi-Word Tokens (MWTs)** | **{total_mwts:,}** |",
        "",
        "## Reproducing Locally: Clone All Treebanks on Your Laptop",
        "",
        "To keep this GitHub repository lightweight, the `treebanks/` directory is gitignored and **not committed** to version control. Anyone working with this repository can clone all 51 treebanks locally with a single command:",
        "",
        "```bash",
        "# Clone all 51 treebanks from treebank-list.tsv into ./treebanks/ (shallow clone, 8 parallel jobs)",
        "./scripts/clone-treebanks.sh",
        "",
        "# Optional: update already-cloned treebanks later",
        "./scripts/clone-treebanks.sh --update",
        "",
        "# Alternative Python fetcher (cross-platform)",
        "python3 scripts/fetch_treebanks.py",
        "```",
        "",
        "Once cloned, refresh all audits, Grew results, and generated data tables with:",
        "",
        "```bash",
        "python3 scripts/run_all.py",
        "```",
        "",
    ]

    # Master dimensions table sourced directly from editable data/treebanks_catalog.csv
    headers = [
        "Language", "Treebank", "Since", "Genre", "License",
        "Sentences", "Tokens", "Words", "Splits (sentences)", "Notes",
    ] + extra_cols
    aligns = [
        "---", "---", "---", "---", "---",
        "---:", "---:", "---:", "---", "---",
    ] + ["---"] * len(extra_cols)

    lines += [
        f"## All {len(csv_rows)} Curated Treebanks — Dimensions & Metadata (UD v2.19)",
        "",
        f"Editable CSV source on GitHub: [`data/treebanks_catalog.csv`]({GITHUB_BLOB}/data/treebanks_catalog.csv) *(edit `notes` or metadata directly in the CSV — you can use `@NoteYourName: ...` — then run `python3 scripts/build_treebank_catalog.py` or `python3 scripts/build_docs.py`)*.",
        "",
        "| " + " | ".join(headers) + " |",
        "|" + "|".join(aligns) + "|",
    ]

    def fmt_num(val):
        s = str(val or "").replace(",", "").strip()
        return f"{int(s):,}" if s.isdigit() else clean_md(val)

    for r in csv_rows:
        repo = r.get("repo", "")
        anchor = repo.lower() if repo else f"{r.get('code','')}-{r.get('treebank','')}".lower()
        tb_link = f"[`{r.get('treebank', '')}`](#{anchor})"
        vals = [
            f"**{clean_md(r.get('language', ''))}** (`{clean_md(r.get('code', ''))}`)",
            tb_link,
            clean_md(r.get("since", "—") or "—"),
            clean_md(r.get("genre", "—") or "—"),
            clean_md(r.get("license", "—") or "—"),
            f"**{fmt_num(r.get('sentences', ''))}**",
            f"**{fmt_num(r.get('tokens', ''))}**",
            fmt_num(r.get("words", "")),
            clean_md(r.get("splits", "")),
            clean_md(r.get("notes", "")),
        ] + [clean_md(r.get(ec, "")) for ec in extra_cols]
        lines.append("| " + " | ".join(vals) + " |")

    # Detailed descriptions grouped by language
    lines += ["", "## Detailed Treebank Descriptions by Language", ""]
    lang_order = []
    by_lang = defaultdict(list)
    for t in tbs:
        if t["code"] not in by_lang:
            lang_order.append((t["code"], t["language"], t["tier"], t["branch"]))
        by_lang[t["code"]].append(t)

    for code, lang_name, tier, branch in lang_order:
        lang_tbs = by_lang[code]
        lsents = sum(x["sentences"] for x in lang_tbs)
        ltoks = sum(x["tokens"] for x in lang_tbs)
        lwords = sum(x["words"] for x in lang_tbs)
        lines.append(f"### {lang_name} (`{code}`) — {len(lang_tbs)} treebank{'s' if len(lang_tbs)!=1 else ''}")
        lines.append("")
        lines.append(
            f"*{tier} · {branch} · Total v2.19: **{lsents:,}** sentences, **{ltoks:,}** tokens, **{lwords:,}** syntactic words*"
        )
        lines.append("")
        for t in lang_tbs:
            rm = t.get("readme", {})
            summary = rm.get("summary") or "No summary provided in repository README."
            lines.append(f"#### `{t['repo']}`")
            lines.append("")
            lines.append(f"{summary}")
            lines.append("")
            lines.append(
                f"- **Dimensions (UD v2.19)**: **{t['sentences']:,}** sentences · **{t['tokens']:,}** tokens · **{t['words']:,}** syntactic words · **{t['mwts']:,}** MWTs ({fmt_splits(t.get('splits', {}))})"
            )
            lines.append(
                f"- **Metadata**: Maintainer: {t.get('maintainer') or '—'} · Since: `{rm.get('since') or '—'}` · Genre: `{rm.get('genre') or '—'}` · License: `{rm.get('license') or '—'}`"
            )
            lines.append(
                f"- **Annotation Provenance**: Lemmas `{rm.get('lemmas_src') or '—'}` · UPOS `{rm.get('upos_src') or '—'}` · XPOS `{rm.get('xpos_src') or '—'}` · Features `{rm.get('feats_src') or '—'}` · Relations `{rm.get('rels_src') or '—'}`"
            )
            note = notes_by_key.get((t["code"], t["treebank"]), "").strip()
            if note:
                lines.append(f"- **Team Notes**: {note}")
            lines.append(f"- **Repository**: [{t['url']}]({t['url']})")
            lines.append("")

    md_text = "\n".join(lines) + "\n"
    os.makedirs(DOCS_TB_DIR, exist_ok=True)
    with open(os.path.join(DOCS_TB_DIR, "README.md"), "w", encoding="utf8") as f:
        f.write(md_text)

    print(f"Wrote {EDITABLE_CSV} and docs/treebanks/README.md ({len(csv_rows)} rows).")


if __name__ == "__main__":
    main()
