# UD Guidelines Structure — Cross-Romance Comparison

Mirrors the exact official **UD Guidelines** table of contents ([universaldependencies.org/guidelines.html](https://universaldependencies.org/guidelines.html)), showing for **every UD section** which of the **14 curated Romance varieties** (synced to UD v2.19) document it.

Each section page contains:
1. **UD General Reference**
2. **Language Coverage Table** (`✓` / `-`)
3. **Expandable Language-Specific Texts Compared** — sourced from editable `docs/ud-structure/texts/<slug>.md` files supporting inline `@NoteYourName: ...` annotations
4. **Cross-Language & UD General Comparison Matrix** — sourced from editable [`data/ud-structure/`](https://github.com/ellepannitto/romance-annotation/tree/main/data/ud-structure) CSV files (items on rows, `UD` + 14 languages on color-coded columns + `notes`)
5. **Embedded Grew Query Results (51 Curated Treebanks, UD v2.19)** — collapsible empirical corpus checks (Grew patterns, `universal.grew.fr` links, language summaries, editable [`data/grew-results/`](https://github.com/ellepannitto/romance-annotation/tree/main/data/grew-results) 51-treebank tables, and matched sentences) embedded directly in each primary UD section

Legend: `✓` = documented · `-` = undocumented.

## Basic principles

| UD Guidelines Section | [`ca`](/languages/ca/) | [`es`](/languages/es/) | [`fr`](/languages/fr/) | [`gl`](/languages/gl/) | [`it`](/languages/it/) | [`pt`](/languages/pt/) | [`ro`](/languages/ro/) | [`lij`](/languages/lij/) | [`oc`](/languages/oc/) | [`sc`](/languages/sc/) | [`scn`](/languages/scn/) | [`fro`](/languages/fro/) | [`frm`](/languages/frm/) | [`pro`](/languages/pro/) | Coverage |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|
| [**Tokenization and word segmentation**](/ud-structure/01-tokenization) ([UD ↗](https://universaldependencies.org/u/overview/tokenization.html)) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **14/14** |
| [**Morphology**](/ud-structure/02-morphology) ([UD ↗](https://universaldependencies.org/u/overview/morphology.html)) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **14/14** |
| [**Syntax**](/ud-structure/03-syntax) ([UD ↗](https://universaldependencies.org/u/overview/syntax.html)) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **14/14** |
| [**Enhanced dependencies**](/ud-structure/04-enhanced-dependencies) ([UD ↗](https://universaldependencies.org/u/overview/enhanced-syntax.html)) | - | - | - | - | - | ✓ | - | - | - | - | - | - | - | - | **1/14** |
| [**Typos and other errors in underlying text**](/ud-structure/05-typos) ([UD ↗](https://universaldependencies.org/u/overview/typos.html)) | - | ✓ | ✓ | - | ✓ | ✓ | - | ✓ | - | - | - | - | - | - | **5/14** |

## Annotation guidelines

| UD Guidelines Section | [`ca`](/languages/ca/) | [`es`](/languages/es/) | [`fr`](/languages/fr/) | [`gl`](/languages/gl/) | [`it`](/languages/it/) | [`pt`](/languages/pt/) | [`ro`](/languages/ro/) | [`lij`](/languages/lij/) | [`oc`](/languages/oc/) | [`sc`](/languages/sc/) | [`scn`](/languages/scn/) | [`fro`](/languages/fro/) | [`frm`](/languages/frm/) | [`pro`](/languages/pro/) | Coverage |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|
| [**Nominals**](/ud-structure/06-nominals) ([UD ↗](https://universaldependencies.org/u/overview/nominal-syntax.html)) | ✓ | ✓ | ✓ | - | ✓ | ✓ | ✓ | ✓ | - | - | ✓ | ✓ | ✓ | - | **10/14** |
| [**Simple clauses**](/ud-structure/07-simple-clauses) ([UD ↗](https://universaldependencies.org/u/overview/simple-syntax.html)) | ✓ | ✓ | ✓ | - | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **13/14** |
| [**Complex clauses**](/ud-structure/08-complex-clauses) ([UD ↗](https://universaldependencies.org/u/overview/complex-syntax.html)) | ✓ | ✓ | ✓ | - | ✓ | ✓ | ✓ | ✓ | ✓ | - | ✓ | ✓ | ✓ | ✓ | **12/14** |
| [**Comparative constructions**](/ud-structure/09-comparatives) ([UD ↗](https://universaldependencies.org/u/overview/comparatives.html)) | ✓ | ✓ | ✓ | - | ✓ | ✓ | - | ✓ | - | - | - | - | - | - | **6/14** |
| [**Other constructions**](/ud-structure/10-other-constructions) ([UD ↗](https://universaldependencies.org/u/overview/specific-syntax.html)) | - | ✓ | ✓ | - | ✓ | ✓ | ✓ | ✓ | ✓ | - | - | ✓ | - | ✓ | **9/14** |

## Documentation of tags, features and relations

| UD Guidelines Section | [`ca`](/languages/ca/) | [`es`](/languages/es/) | [`fr`](/languages/fr/) | [`gl`](/languages/gl/) | [`it`](/languages/it/) | [`pt`](/languages/pt/) | [`ro`](/languages/ro/) | [`lij`](/languages/lij/) | [`oc`](/languages/oc/) | [`sc`](/languages/sc/) | [`scn`](/languages/scn/) | [`fro`](/languages/fro/) | [`frm`](/languages/frm/) | [`pro`](/languages/pro/) | Coverage |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|
| [**POS tags**](/ud-structure/11-pos-tags) ([UD ↗](https://universaldependencies.org/u/pos/index.html)) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **14/14** |
| [**Features**](/ud-structure/12-features) ([UD ↗](https://universaldependencies.org/u/feat/index.html)) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **14/14** |
| [**Layered features**](/ud-structure/13-layered-features) ([UD ↗](https://universaldependencies.org/u/overview/feat-layers.html)) | ✓ | ✓ | ✓ | - | - | - | ✓ | - | - | - | - | - | - | - | **4/14** |
| [**Syntactic relations**](/ud-structure/14-syntactic-relations) ([UD ↗](https://universaldependencies.org/u/dep/index.html)) | ✓ | ✓ | ✓ | - | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **13/14** |
| [**MISC attributes**](/ud-structure/15-misc-attributes) ([UD ↗](https://universaldependencies.org/misc.html)) | ✓ | ✓ | ✓ | - | ✓ | ✓ | - | ✓ | - | - | - | - | - | - | **6/14** |
| [**Foreign expressions and code-switching**](/ud-structure/16-foreign-expressions) ([UD ↗](https://universaldependencies.org/foreign.html)) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | - | - | - | - | - | - | - | - | **6/14** |

## Page-by-Page Recap of Specific UD Pages (`pos/`, `feat/`, `dep/`)

Compare individual language-specific pages side-by-side (e.g., `det:poss`, `iobj`, `Clitic`, `AUX`, `acl:relcl`) across all languages that document them:
- [**All Specific Pages Recap Overview**](/ud-structure/recap/)
- [**POS Tags Recap (17 pages)**](/ud-structure/recap/pos) · [**Features Recap (33 pages)**](/ud-structure/recap/feat) · [**Syntactic Relations & Subtypes Recap (108 pages)**](/ud-structure/recap/dep)

## Universal / Format-Only UD Pages (Non-Language-Specific)

These items from [guidelines.html](https://universaldependencies.org/guidelines.html) are universal technical specifications rather than language-specific guidelines:
- [CoNLL-U format](https://universaldependencies.org/format.html) & [extensions](https://universaldependencies.org/ext-format.html)
- [Conversion from other tagsets](https://universaldependencies.org/tagset-conversion/index.html)
- [Guidelines change history](https://universaldependencies.org/changes.html) & [Incubator for Construction-Oriented Documentation](https://universaldependencies.org/workgroups/newdoc/index.html)
- Auto-generated data surveys: [Enhanced in data](https://universaldependencies.org/survey-enhanced.html), [Features in data](https://universaldependencies.org/survey-feats.html), [Relations in data](https://universaldependencies.org/survey-deprel.html), [MISC in data](https://universaldependencies.org/survey-misc.html)

*(Machine-readable coverage matrix on GitHub: [`data/ud-structure/ud_structure_coverage.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/ud_structure_coverage.csv))*
