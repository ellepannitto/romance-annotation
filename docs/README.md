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

## 7. Links
@NoteBruno: I add this section here. Maybe it should be moved elsewhere?

### Grew tables
New tables with the 51 selected treebanks.
 - Feats usage: https://tables.grew.fr/?data=rud_feats/FEATS
 - Deprel usage: https://tables.grew.fr/?data=rud_deps/DEPS

Note that if you want to focus on one language, you can use the filtering on rows.
For instance: 
 - Feats in Italian treebanks: https://tables.grew.fr/?data=rud_feats/FEATS&rows=UD_Italian → it shows that PUD does not use `VerbForm`, `Poss` or `NumType` for instance.

By default, the number of occurrences are shown, it is difficult to compare because of the difference in size in the treebanks. You can change it to display “Ratio / sents”.

### Grew-match links by languages on UD 2.19
 - [French (7 treebanks)](https://universal.grew.fr/?corpus_list=UD_French-GSD@2.19,UD_French-ParisStories@2.19,UD_French-ParTUT@2.19,UD_French-PUD@2.19,UD_French-Rhapsodie@2.19,UD_French-Sequoia@2.19,UD_French-FQB@2.19). Note: without **UD_French-ALTS** (sixteenth-century) and **UD_French-PoitevinDIVITAL** (Poitevin-Saintongeais).
 - [Italian (10 treebanks)](https://universal.grew.fr/?corpus_list=bUD_Italian-ISDT@2.19,UD_Italian-KIParlaForest@2.19,UD_Italian-MarkIT@2.19,UD_Italian-ParlaMint@2.19,UD_Italian-ParTUT@2.19,UD_Italian-PoSTWITA@2.19,UD_Italian-PUD@2.19,UD_Italian-TWITTIRO@2.19,UD_Italian-Valico@2.19,UD_Italian-VIT@2.19). Note: without **UD_Italina_OLD**, without enhanced dependencies for **UD_Italian-ISDT**.
 - [Portuguese (10 treebanks)](https://universal.grew.fr/?corpus_list=UD_Portuguese-Alienista@2.19,UD_Portuguese-Bosque@2.19,UD_Portuguese-CINTIL@2.19,UD_Portuguese-DANTEStocks@2.19,UD_Portuguese-GSD@2.19,UD_Portuguese-PetroGold@2.19,UD_Portuguese-PortJur@2.19,bUD_Portuguese-Porttinari@2.19,UD_Portuguese-PPrincipe@2.19,UD_Portuguese-PUD@2.19). Note: without enhanced dependencies for **UD_Portuguese-Porttinari**.
 - [Romanian (6 treebanks)](https://universal.grew.fr/?corpus_list=UD_Romanian-ArT@2.19,UD_Romanian-MolDoRo@2.19,UD_Romanian-Nonstandard@2.19,UD_Romanian-RRT@2.19,UD_Romanian-SiMoNERo@2.19,UD_Romanian-TueCL@2.19.).
 - [Spanish (4 treebanks)](https://universal.grew.fr/?corpus_list=bUD_Spanish-AnCora@2.19,UD_Spanish-COSER@2.19,UD_Spanish-GSD@2.19,UD_Spanish-PUD@2.19). Note: without enhanced dependencies for **UD_Spanish-AnCora**.

### Multilingual Grew-match links
 - [Romance PUD (French, Galician, Italian, Portuguese and Spanish)](https://universal.grew.fr/?corpus_list=UD_French-PUD@2.19,UD_Galician-PUD@2.19,UD_Italian-PUD@2.19,UD_Portuguese-PUD@2.19,UD_Spanish-PUD@2.19)
 - [All 14 languages](https://universal.grew.fr/?corpus_list=UD_French-PUD@2.19,UD_Galician-PUD@2.19,UD_Italian-PUD@2.19,UD_Portuguese-PUD@2.19,UD_Spanish-PUD@2.19,bUD_Catalan-AnCora@2.19,UD_Romanian-SiMoNERo@2.19,UD_Ligurian-GLT@2.19,UD_Occitan-TTB@2.19,UD_Sardinian-ContSar@2.19,UD_Sicilian-STB@2.19,UD_Middle_French-ALTM@2.19,UD_Old_French-ALTM@2.19,UD_Old_Occitan-CronOc@2.19): 5 PUD, completed by one treebank for each other language.
   - ex: [Usage of `PronType` with upos `DET`](https://universal.grew.fr/?custom=6b166ea7e9a48)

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
