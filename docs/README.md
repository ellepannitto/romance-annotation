# UD Romance Annotation Explorer

Welcome to the collaborative workspace of the **Romance Universal Dependencies** working group (**Ludovica, Sylvain, Bruno, Natasha, Madalina, Santiago, and Antoni**).

This site supports a systematic, empirical comparison of **Universal Dependencies (UD)** annotation guidelines and the **51 curated Romance treebanks (UD v2.19)** listed in [`treebank-list.tsv`](https://github.com/ellepannitto/romance-annotation/blob/main/treebank-list.tsv) across **14 Romance varieties** (`ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`), anchored in *The Oxford Guide to the Romance Languages* (Ledgeway & Maiden, 2016).

> **New here?** Read the [**Collaborators' Guide & Notes Reference**](/collaborators) for workflow instructions, editable CSVs, and safe-editing conventions.

---

## 1. Treebanks (UD v2.19)

| Page | What you'll find | Source on GitHub |
|---|---|---|
| **[Catalog & Dimensions](/treebanks/)** | Descriptions, genres, licenses, splits, annotation provenance, and v2.19 sizes for all 51 curated treebanks + [`clone-treebanks.sh`](https://github.com/ellepannitto/romance-annotation/blob/main/scripts/clone-treebanks.sh) | [`data/treebanks_catalog.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/treebanks_catalog.csv) |
| **[Unified Statistics Tables](/comparisons/)** | 14-language summaries + 4 focused 51-treebank tables (Overview, UPOS %, Deprels %, Subtypes %) with genre pills, medians, and outlier highlights | [`data/treebank_statistics.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/treebank_statistics.csv) |

## 2. UD Documentation Comparison

| Page | What you'll find | Source on GitHub |
|---|---|---|
| **[By UD Guidelines Section](/ud-structure/)** | Mirrors `universaldependencies.org/guidelines.html` (16 sections) with coverage matrix, expandable texts, UD + 14-language comparison tables, and linked Grew results | [`docs/ud-structure/texts/`](https://github.com/ellepannitto/romance-annotation/tree/main/docs/ud-structure/texts) & [`data/ud-structure/`](https://github.com/ellepannitto/romance-annotation/tree/main/data/ud-structure) |
| **[By Specific Page: POS / Feat / Dep](/ud-structure/recap/)** | Page-by-page comparison of all **17 POS**, **33 Features**, and **108 Relations/Subtypes** (e.g. `det:poss`, `Clitic`, `ADJ`) with UD General definitions and Grew links | [`docs/ud-structure/recap/`](https://github.com/ellepannitto/romance-annotation/tree/main/docs/ud-structure/recap) |
| **[By Language (15 varieties)](/languages/)** | Full cleaned UD documentation per Romance variety (synced to UD v2.19) | [`romance-docs/`](https://github.com/ellepannitto/romance-annotation/tree/main/romance-docs) |
| **[Phenomena Summary Tables](/comparison)** | Concise primary-source overview across 9 core Romance phenomena | [`docs/comparison.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/comparison.md) |

## 3. Grew Query Results (18 Phenomena)

| Page | What you'll find | Source on GitHub |
|---|---|---|
| **[All 18 Grew Query Suites](/grew-results/)** | 79 standard Grew patterns testing the traits highlighted in the language-specific UD docs across all 51 treebanks, with language summaries, 51-treebank tables, matched sentences, and `universal.grew.fr` links | [`data/grew-results/`](https://github.com/ellepannitto/romance-annotation/tree/main/data/grew-results) · [`data/grew-suite/`](https://github.com/ellepannitto/romance-annotation/tree/main/data/grew-suite) |

## 4. Oxford Guide to the Romance Languages (Ledgeway & Maiden, 2016)

| Page | What you'll find | Source on GitHub |
|---|---|---|
| **[Volume Overview](/oxford-romance/)** | Structured map of all 47 chapters synthesized from the volume | [`docs/oxford-romance/README.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/oxford-romance/README.md) |
| **[Foundations, Typology & Classifications](/oxford-romance/foundations)** | From Latin to Romance, configurationality, SAE typology, and classifications (Ch. 1, 4, 5, 6) | [`docs/oxford-romance/foundations.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/oxford-romance/foundations.md) |
| **[Language-by-Language Profiles (12)](/oxford-romance/languages/)** | Structural summaries of all 12 Part III language/dialect areas (Ch. 8, 13–23) cross-linked to UD | [`docs/oxford-romance/languages/`](https://github.com/ellepannitto/romance-annotation/tree/main/docs/oxford-romance/languages) |
| **[Comparative Phenomena (7 pathways / 31 chapters)](/oxford-romance/phenomena/)** | Cross-Romance synthesis of morphology, nominal group, pronouns/clitics, clause/discourse, verb/TMA/voice, negation/copula, and subordination | [`docs/oxford-romance/phenomena/`](https://github.com/ellepannitto/romance-annotation/tree/main/docs/oxford-romance/phenomena) |

## 5. Romance Unified Guidelines — Incubator

| Page | What you'll find | Source on GitHub |
|---|---|---|
| **[Incubator Overview (16 UD Sections)](/incubator/)** | Collaborative drafting space for pan-Romance unified UD guidelines following the exact official UD structure, pre-seeded with open cross-Romance issues, Decision Logs, and `@NoteAuthor:` discussion | [`docs/incubator/`](https://github.com/ellepannitto/romance-annotation/tree/main/docs/incubator) |

## 6. Team & Meetings

- **[Collaborators' Guide & `@NoteAuthor:` Colors](/collaborators)** — team guidelines, color assignments, and editing instructions
- **[Meeting Notes](/meetings/)** — [Meeting — December 1, 2026](/meetings/2026-12-01) ([source on GitHub](https://github.com/ellepannitto/romance-annotation/blob/main/docs/meetings/2026-12-01.md))

---

## Quick Local Usage

```bash
# Preview locally (pure Python, no Node.js needed)
python3 -m http.server -d docs 8000

# Clone all 51 UD v2.19 treebanks locally (gitignored)
./scripts/clone-treebanks.sh

# Refresh data tables & Grew results after editing CSVs or @NoteAuthor: texts
python3 scripts/build_docs.py
python3 scripts/build_ud_structure.py
python3 scripts/build_specific_recap.py
python3 scripts/run_grew_queries.py
```
