# Specific UD Pages Recap (`pos/`, `feat/`, `dep/`)

[← Back to UD Guidelines Structure](/ud-structure/)

Page-by-page cross-Romance comparison of every individual **POS tag**, **morphological feature**, and **dependency relation / subtype** that has a dedicated documentation page in `romance-docs/` (synced to UD v2.19).

Click any category below to browse the `✓` / `-` matrix and open the side-by-side text comparison for any specific page (for example, [`det:poss`](/ud-structure/recap/dep/det-poss), [`iobj`](/ud-structure/recap/dep/iobj), [`Clitic`](/ud-structure/recap/feat/Clitic), or [`AUX`](/ud-structure/recap/pos/AUX_)):

| Category | Total Unique Pages | Shared by ≥2 Languages | Single-Language Only | Recap Matrix |
|---|---:|---:|---:|---|
| **POS tags** (`pos/*.md`) | **17** | 17 | 0 | [Open POS Recap →](/ud-structure/recap/pos) |
| **Features** (`feat/*.md`) | **33** | 18 | 15 | [Open Features Recap →](/ud-structure/recap/feat) |
| **Syntactic relations & subtypes** (`dep/*.md`) | **108** | 64 | 44 | [Open Relations & Subtypes Recap →](/ud-structure/recap/dep) |

All per-item comparison texts live in editable files under `docs/ud-structure/recap/<cat>/texts/<slug>.md` and support inline `@NoteYourName: ...` annotations (run `python3 scripts/build_specific_recap.py` after editing).
