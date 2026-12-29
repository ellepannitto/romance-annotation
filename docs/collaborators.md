# Collaborators' Guide & Annotation Notes

Welcome to the **UD Romance Annotation** collaborative workspace!

Our shared goal is to inspect, discuss, and harmonize UD annotation choices across Romance languages — documenting where existing guidelines diverge, checking what treebanks actually do, and recording agreed decisions directly inside this repository.

---

## Team & Personal `@NoteAuthor:` Colors

You can leave a color-coded comment **on any page of this website** (or inside any editable `texts/*.md` file or CSV `notes` column) simply by writing `@Note<YourName>: ...` on its own line. Each collaborator has an assigned color so it is immediately clear who proposed or flagged an item:

| Collaborator | Tag to write | Assigned Color |
|---|---|---|
| **Ludovica** | `@NoteLudovica: ...` | Violet |
| **Sylvain** | `@NoteSylvain: ...` | Royal Blue |
| **Bruno** | `@NoteBruno: ...` | Emerald Green |
| **Natasha** | `@NoteNatasha: ...` | Rose Pink |
| **Madalina** | `@NoteMadalina: ...` | Amber Gold |
| **Santiago** | `@NoteSantiago: ...` | Teal |
| **Antoni** | `@NoteAntoni: ...` | Crimson Red |

### Live Preview of Collaborator Note Callouts

@NoteLudovica: Example note — use violet for Ludovica's comments anywhere on the site.
@NoteSylvain: Example note — use royal blue for Sylvain's comments anywhere on the site.
@NoteBruno: Example note — use emerald green for Bruno's comments anywhere on the site.
@NoteNatasha: Example note — use rose pink for Natasha's comments anywhere on the site.
@NoteMadalina: Example note — use amber gold for Madalina's comments anywhere on the site.
@NoteSantiago: Example note — use teal for Santiago's comments anywhere on the site.
@NoteAntoni: Example note — use crimson red for Antoni's comments anywhere on the site.

*(Matching is case-insensitive on the name, e.g. `@NoteSylvain:` or `@Notesylvain:`, and supports inline `` `code` ``, `**bold**`, and Markdown links `[label](https://...)`. Any other `@NoteGuest:` tag renders in neutral slate. Want to change your color or add a new collaborator? Edit [`docs/collaborator-colors.css`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/collaborator-colors.css).)*

> **VERY IMPORTANT**: If you don't like your assigned color, you can edit your `.note-<yourname>` line directly in [`docs/collaborator-colors.css`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/collaborator-colors.css) (update `--note-accent`, `--note-border`, `--note-bg`, and `--note-text` to any hex colors you prefer — changes take effect everywhere on the site immediately!).

You can edit everything directly in the GitHub web interface, or clone the repo locally to preview changes and run corpus queries:

```bash
# 1. Clone this repository
git clone https://github.com/ellepannitto/romance-annotation.git
cd romance-annotation

# 2. Preview the website locally (Python 3 stdlib only, no Node.js)
python3 -m http.server -d docs 8000
# Open http://localhost:8000

# 3. (Optional) Clone all 51 UD v2.19 treebanks locally (gitignored, ~30s)
./scripts/clone-treebanks.sh

# 4. (Optional) Re-run all scripts & refresh generated data tables
python3 scripts/run_all.py
```

---

## Safe Editing Rules (What Scripts Never Overwrite)

- **Always safe to edit manually** (scripts never touch these): `docs/README.md`, `docs/_sidebar.md`, `docs/index.html`, `docs/collaborator-colors.css`, `docs/collaborators.md`, `docs/incubator/`, `docs/oxford-romance/`, `docs/comparison.md`, `docs/meetings/`.
- **Safe editable data sources** (preserved by scripts on re-run): all CSVs under [`data/`](https://github.com/ellepannitto/romance-annotation/tree/main/data) (`treebanks_catalog.csv`, `treebank_statistics.csv`, `ud-structure/*.csv`, `grew-results/*.csv`), plus `docs/ud-structure/texts/*.md` and `docs/ud-structure/recap/*/texts/*.md`.
- **Never commit `treebanks/` or `oxford-romance/`**: both are listed in [`.gitignore`](https://github.com/ellepannitto/romance-annotation/blob/main/.gitignore) so the repo stays lightweight and free of copyrighted PDFs.

---

## Repository Structure

Everything runs on **Python 3 (standard library only)** and **Docsify** — no Node.js, no `npm`, and no build step required. Data (editable CSVs, cached stats JSON, and `.grew` files), scripts, and website pages (pure Markdown) are cleanly separated:

```text
.
├── treebank-list.tsv                  # Curated list of the 51 Romance UD v2.19 treebanks
├── data/                              # All editable CSVs, cached JSON stats, and .grew suites
│   ├── treebanks_catalog.csv          # Metadata, dimensions & notes for all 51 treebanks
│   ├── treebank_statistics.csv        # Transposed feature × 51-treebank statistics table
│   ├── ud-structure/                  # 16 UD Guidelines comparison CSV matrices (+ coverage CSV)
│   ├── grew-results/                  # 18 per-phenomenon Grew query CSVs & embeddable fragments/
│   ├── grew-suite/                    # 18 exported standard .grew query files
│   ├── treebanks_stats.json           # Cached CoNLL-U statistics (v2.19)
│   └── ud_universal_defs.json         # Cached official UD General definitions
├── docs/                              # Pure Markdown Docsify website (served by GitHub Pages)
│   ├── index.html                     # Docsify config, universal @NoteAuthor plugin & CSS
│   ├── collaborator-colors.css        # Standalone collaborator color map for @NoteAuthor tags
│   ├── README.md & _sidebar.md        # Website home page & navigation sidebar
│   ├── collaborators.md               # This guide
│   ├── comparison.md                  # Concise cross-Romance phenomena summary tables
│   ├── treebanks/                     # Rendered UD v2.19 catalog page (from data/)
│   ├── comparisons/                   # Rendered unified statistics table (from data/)
│   ├── ud-structure/                  # 16 UD section pages (with embedded Grew results), texts/, and 158 recap/ pages
│   ├── incubator/                     # Romance unified guidelines drafts (16 UD sections, manual MD)
│   ├── oxford-romance/                # Structured summary of the Oxford Guide (47 chapters)
│   ├── languages/                     # Cleaned per-language UD documentation (15 varieties)
│   └── meetings/                      # Team meeting minutes
├── scripts/                           # All reproducible Python & shell scripts in one place
│   ├── clone-treebanks.sh             # Fast parallel shallow-clone script for all 51 treebanks
│   ├── fetch_treebanks.py             # Cross-platform Python treebank fetcher
│   ├── audit_treebanks.py             # Recomputes data/treebanks_stats.json from local .conllu files
│   ├── build_treebank_catalog.py      # Refreshes docs/treebanks/ from data/treebanks_catalog.csv
│   ├── build_ud_structure.py          # Refreshes docs/ud-structure/ from data/ & texts/
│   ├── build_specific_recap.py        # Refreshes docs/ud-structure/recap/ (158 POS/Feat/Dep pages)
│   ├── run_grew_queries.py            # Runs all 18 Grew suites locally & updates data/grew-results/fragments/
│   ├── build_docs.py                  # Refreshes rendered catalog & statistics tables from data/
│   └── run_all.py                     # Runs the full audit + Grew + Docsify refresh pipeline
├── romance-docs/                      # Local sync of UniversalDependencies/docs (v2.19)
├── oxford-romance/                    # [gitignored] Local PDFs of the Oxford Guide
└── treebanks/                         # [gitignored] Locally cloned UD .conllu treebanks
```

### How Edits Flow to the Website

| What you want to change | Where to edit | Script to refresh (if needed) |
|---|---|---|
| Add a `@NoteAuthor:` comment on a standalone page (Home, Oxford Guide, Meetings, etc.) | Any `.md` file in [`docs/`](https://github.com/ellepannitto/romance-annotation/tree/main/docs) via **Edit this page on GitHub ↗** | *None* (rendered live by Docsify) |
| Customize your `@NoteAuthor:` color | [`docs/collaborator-colors.css`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/collaborator-colors.css) | *None* (loaded live by Docsify) |
| Add/edit notes or rows in Catalog or Statistics | [`data/treebanks_catalog.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/treebanks_catalog.csv) or [`data/treebank_statistics.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/treebank_statistics.csv) | `python3 scripts/build_docs.py` |
| Edit UD section comparison tables or inline guideline notes | [`data/ud-structure/`](https://github.com/ellepannitto/romance-annotation/tree/main/data/ud-structure) or [`docs/ud-structure/texts/`](https://github.com/ellepannitto/romance-annotation/tree/main/docs/ud-structure/texts) | `python3 scripts/build_ud_structure.py` |
| Edit specific POS / Feature / Relation recap notes | [`docs/ud-structure/recap/`](https://github.com/ellepannitto/romance-annotation/tree/main/docs/ud-structure/recap) (`*/texts/*.md`) | `python3 scripts/build_specific_recap.py` |
| Add notes to Grew query tables or re-run queries locally | [`data/grew-results/`](https://github.com/ellepannitto/romance-annotation/tree/main/data/grew-results) | `python3 scripts/run_grew_queries.py && python3 scripts/build_ud_structure.py` |
| Edit meeting minutes | [`docs/meetings/`](https://github.com/ellepannitto/romance-annotation/tree/main/docs/meetings) | *None* (rendered live by Docsify) |
