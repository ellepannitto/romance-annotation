# Curated Romance Treebanks Catalog (UD v2.19)

Complete catalog of the **51 curated Romance treebanks** listed in [`treebank-list.tsv`](https://github.com/ellepannitto/romance-annotation/blob/main/treebank-list.tsv) across **14 Romance varieties**, with official descriptions, genres, licenses, annotation provenance, and exact corpus dimensions updated to **Universal Dependencies v2.19** (November 2026).

## Corpus Totals (UD v2.19)

| Metric | Total (51 Curated Treebanks) |
|---|---:|
| **Languages / Varieties** | **14** |
| **Treebanks** | **51** |
| **Sentences** | **296,667** |
| **Surface Tokens** | **6,437,958** |
| **Syntactic Words** | **6,696,323** |
| **Multi-Word Tokens (MWTs)** | **258,070** |

## Reproducing Locally: Clone All Treebanks on Your Laptop

To keep this GitHub repository lightweight, the `treebanks/` directory is gitignored and **not committed** to version control. Anyone working with this repository can clone all 51 treebanks locally with a single command:

```bash
# Clone all 51 treebanks from treebank-list.tsv into ./treebanks/ (shallow clone, 8 parallel jobs)
./scripts/clone-treebanks.sh

# Optional: update already-cloned treebanks later
./scripts/clone-treebanks.sh --update

# Alternative Python fetcher (cross-platform)
python3 scripts/fetch_treebanks.py
```

Once cloned, refresh all audits, Grew results, and generated data tables with:

```bash
python3 scripts/run_all.py
```

## All 51 Curated Treebanks — Dimensions & Metadata (UD v2.19)

Editable CSV source on GitHub: [`data/treebanks_catalog.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/treebanks_catalog.csv) *(edit `notes` or metadata directly in the CSV — you can use `@NoteYourName: ...` — then run `python3 scripts/build_treebank_catalog.py` or `python3 scripts/build_docs.py`)*.

| Language | Treebank | Since | Genre | License | Sentences | Tokens | Words | Splits (sentences) | Notes |
|---|---|---|---|---|---:|---:|---:|---|---|
| **Catalan** (`ca`) | [`AnCora`](#ud_catalan-ancora) | UD v1.3 | news | CC BY 4.0 | **16,678** | **531,390** | 547,262 | train: 13,123 / dev: 1,709 / test: 1,846 |  |
| **French** (`fr`) | [`GSD`](#ud_french-gsd) | UD v1.0 | blog news reviews wiki | CC BY-SA 4.0 | **16,342** | **389,368** | 400,203 | train: 14,450 / dev: 1,476 / test: 416 |  |
| **French** (`fr`) | [`ALTS`](#ud_french-alts) | UD v2.16 | legal | CC BY-SA 4.0 | **2,026** | **66,817** | 68,088 | train: 1,202 / dev: 154 / test: 670 |  |
| **French** (`fr`) | [`Sequoia`](#ud_french-sequoia) | UD v2.0 | wiki medical news nonfiction | LGPL-LR | **3,099** | **68,593** | 70,502 | train: 2,231 / dev: 412 / test: 456 |  |
| **French** (`fr`) | [`ParisStories`](#ud_french-parisstories) | UD v2.9 | spoken | CC BY-SA 4.0 | **2,776** | **42,251** | 42,775 | train: 1,387 / dev: 692 / test: 697 |  |
| **French** (`fr`) | [`Rhapsodie`](#ud_french-rhapsodie) | UD v2.2 | spoken | CC BY-SA 4.0 | **3,209** | **43,691** | 44,231 | train: 1,288 / dev: 1,081 / test: 840 |  |
| **French** (`fr`) | [`ParTUT`](#ud_french-partut) | UD v2.0 | legal news wiki | CC BY-NC-SA 4.0 | **1,020** | **27,637** | 28,580 | train: 803 / dev: 107 / test: 110 |  |
| **French** (`fr`) | [`PUD`](#ud_french-pud) | UD v2.1 | news wiki | CC BY-SA 3.0 | **1,000** | **24,131** | 24,726 | test: 1,000 |  |
| **French** (`fr`) | [`FQB`](#ud_french-fqb) | UD v2.4 | nonfiction news | LGPL-LR | **2,289** | **23,344** | 23,896 | test: 2,289 |  |
| **French** (`fr`) | [`PoitevinDIVITAL`](#ud_french-poitevindivital) | UD v2.17 | grammar-examples | CC BY-SA 4.0 | **239** | **5,382** | 5,484 | test: 239 |  |
| **Middle French** (`frm`) | [`ALTM`](#ud_middle_french-altm) | UD v2.17 | legal | CC BY-SA 4.0 | **217** | **6,953** | 7,084 | test: 217 |  |
| **Middle French** (`frm`) | [`PROFITEROLE`](#ud_middle_french-profiterole) | UD v2.13 | fiction nonfiction | CC BY-NC-SA 4.0 | **8,418** | **155,379** | 156,961 | train: 6,362 / dev: 800 / test: 1,256 |  |
| **Old French** (`fro`) | [`ALTM`](#ud_old_french-altm) | UD v2.17 | legal | CC BY-SA 4.0 | **553** | **15,076** | 15,285 | test: 553 |  |
| **Old French** (`fro`) | [`PROFITEROLE`](#ud_old_french-profiterole) | UD v2.2 | nonfiction legal poetry | CC BY-NC-SA 3.0 | **20,350** | **237,750** | 240,335 | train: 15,955 / dev: 2,143 / test: 2,252 |  |
| **Galician** (`gl`) | [`TreeGal`](#ud_galician-treegal) | UD v1.4 | news | LGPL-LR | **1,000** | **23,479** | 25,548 | train: 600 / test: 400 |  |
| **Galician** (`gl`) | [`PUD`](#ud_galician-pud) | UD v2.14 | news wiki | CC BY-SA 4.0 | **1,000** | **21,832** | 23,510 | test: 1,000 |  |
| **Galician** (`gl`) | [`CTG`](#ud_galician-ctg) | UD v1.3 | medical legal nonfiction news | CC BY-NC-SA 3.0 | **3,993** | **126,011** | 139,122 | train: 2,272 / dev: 860 / test: 861 |  |
| **Italian** (`it`) | [`ISDT`](#ud_italian-isdt) | UD v1.0 | legal news wiki | CC BY-NC-SA 3.0 | **14,167** | **278,424** | 298,338 | train: 13,121 / dev: 564 / test: 482 |  |
| **Italian** (`it`) | [`VIT`](#ud_italian-vit) | UD v2.4 | nonfiction news | CC BY-NC-SA 3.0 | **10,087** | **259,625** | 280,152 | train: 8,277 / dev: 743 / test: 1,067 |  |
| **Italian** (`it`) | [`Old`](#ud_italian-old) | UD v2.13 | poetry | CC BY-SA 4.0 | **3,419** | **119,060** | 122,024 | train: 2,774 / dev: 308 / test: 337 |  |
| **Italian** (`it`) | [`KIParlaForest`](#ud_italian-kiparlaforest) | UD v2.17 | spoken | CC BY-NC-SA 4.0 | **2,481** | **23,943** | 24,704 | train: 1,211 / dev: 141 / test: 1,129 |  |
| **Italian** (`it`) | [`Valico`](#ud_italian-valico) | UD v2.8 | learner-essays | CC BY-SA 4.0 | **398** | **6,508** | 6,784 | test: 398 |  |
| **Italian** (`it`) | [`ParlaMint`](#ud_italian-parlamint) | UD v2.11 | government legal | CC BY-SA 4.0 | **701** | **19,141** | 20,460 | train: 326 / test: 375 |  |
| **Italian** (`it`) | [`ParTUT`](#ud_italian-partut) | UD v2.0 | legal news wiki | CC BY-NC-SA 4.0 | **2,090** | **51,614** | 55,558 | train: 1,781 / dev: 156 / test: 153 |  |
| **Italian** (`it`) | [`TWITTIRO`](#ud_italian-twittiro) | UD v2.5 | social | CC BY-SA 4.0 | **1,424** | **28,384** | 29,602 | train: 1,138 / dev: 144 / test: 142 |  |
| **Italian** (`it`) | [`PoSTWITA`](#ud_italian-postwita) | UD v2.1 | social | CC BY-NC-SA 4.0 | **6,712** | **119,334** | 124,515 | train: 5,368 / dev: 670 / test: 674 |  |
| **Italian** (`it`) | [`PUD`](#ud_italian-pud) | UD v2.1 | news wiki | CC BY-SA 3.0 | **1,000** | **22,183** | 23,783 | test: 1,000 |  |
| **Italian** (`it`) | [`MarkIT`](#ud_italian-markit) | UD v2.10 | grammar-examples | CC BY 4.0 | **1,292** | **38,237** | 40,488 | train: 611 / dev: 341 / test: 340 |  |
| **Ligurian** (`lij`) | [`GLT`](#ud_ligurian-glt) | UD v2.9 | nonfiction fiction news wiki bible spoken grammar-examples | C-UDA 1.0 | **316** | **6,568** | 6,911 | train: 20 / test: 296 |  |
| **Occitan** (`oc`) | [`TTB`](#ud_occitan-ttb) | UD v2.16 | fiction nonfiction news | CC BY-NC-SA 4.0 | **1,522** | **25,121** | 25,619 | train: 830 / dev: 79 / test: 613 |  |
| **Old Occitan** (`pro`) | [`CronOc`](#ud_old_occitan-cronoc) | UD v2.19 | fiction | CC BY-SA 4.0 | **1,848** | **36,828** | 37,227 | train: 1,229 / dev: 167 / test: 452 |  |
| **Old Occitan** (`pro`) | [`CorAG`](#ud_old_occitan-corag) | UD v2.16 | legal | CC BY-SA 4.0 | **1,995** | **70,995** | 72,998 | train: 1,611 / dev: 145 / test: 239 |  |
| **Portuguese** (`pt`) | [`Bosque`](#ud_portuguese-bosque) | UD v1.2 | news | CC BY-SA 4.0 | **9,357** | **210,958** | 227,827 | train: 7,018 / dev: 1,172 / test: 1,167 |  |
| **Portuguese** (`pt`) | [`GSD`](#ud_portuguese-gsd) | UD v1.3 | blog news | CC BY-SA 4.0 | **12,020** | **296,169** | 318,666 | train: 9,616 / dev: 1,204 / test: 1,200 |  |
| **Portuguese** (`pt`) | [`PUD`](#ud_portuguese-pud) | UD v2.1 | news wiki | CC BY-SA 3.0 | **1,000** | **21,917** | 23,407 | test: 1,000 |  |
| **Portuguese** (`pt`) | [`CINTIL`](#ud_portuguese-cintil) | UD v2.11 | news fiction nonfiction grammar-examples | CC BY-NC-ND 4.0 | **38,400** | **441,991** | 475,860 | train: 30,720 / dev: 3,840 / test: 3,840 |  |
| **Portuguese** (`pt`) | [`PetroGold`](#ud_portuguese-petrogold) | UD v2.11 | academic | CC BY-SA 4.0 | **8,946** | **232,333** | 250,605 | train: 7,170 / dev: 737 / test: 1,039 |  |
| **Portuguese** (`pt`) | [`Porttinari`](#ud_portuguese-porttinari) | UD v2.13 | news | CC BY 4.0 | **8,418** | **157,490** | 168,080 | train: 5,893 / dev: 842 / test: 1,683 |  |
| **Portuguese** (`pt`) | [`PortJur`](#ud_portuguese-portjur) | UD v2.19 | legal | CC BY-SA 4.0 | **2,005** | **91,859** | 101,298 | train: 1,403 / dev: 201 / test: 401 |  |
| **Portuguese** (`pt`) | [`Alienista`](#ud_portuguese-alienista) | UD v2.19 | fiction | CC BY-SA 4.0 | **801** | **19,175** | 20,728 | train: 401 / test: 400 |  |
| **Portuguese** (`pt`) | [`PPrincipe`](#ud_portuguese-pprincipe) | UD v2.19 | fiction | CC BY-SA 4.0 | **1,527** | **16,026** | 16,800 | test: 1,527 |  |
| **Portuguese** (`pt`) | [`DANTEStocks`](#ud_portuguese-dantestocks) | UD v2.15 | social | CC BY 4.0 | **4,042** | **77,576** | 80,998 | train: 3,040 / dev: 501 / test: 501 |  |
| **Romanian** (`ro`) | [`RRT`](#ud_romanian-rrt) | UD v1.2 | wiki legal news fiction medical nonfiction academic | CC BY-SA 4.0 | **9,524** | **218,464** | 218,464 | train: 8,043 / dev: 752 / test: 729 |  |
| **Romanian** (`ro`) | [`SiMoNERo`](#ud_romanian-simonero) | UD v2.5 | medical | CC BY-SA 4.0 | **4,681** | **146,020** | 146,020 | train: 3,747 / dev: 443 / test: 491 |  |
| **Romanian** (`ro`) | [`Nonstandard`](#ud_romanian-nonstandard) | UD v2.1 | bible poetry | CC BY-SA 4.0 | **26,225** | **572,436** | 572,436 | train: 24,121 / dev: 1,052 / test: 1,052 |  |
| **Sardinian** (`sc`) | [`ContSar`](#ud_sardinian-contsar) | UD v2.19 | fiction wiki legal | CC BY-NC-SA 4.0 | **341** | **7,944** | 7,952 | test: 341 |  |
| **Sicilian** (`scn`) | [`STB`](#ud_sicilian-stb) | UD v2.17 | fiction | CC BY-SA 4.0 | **505** | **10,932** | 11,204 | test: 505 |  |
| **Spanish** (`es`) | [`AnCora`](#ud_spanish-ancora) | UD v1.3 | news | CC BY 4.0 | **17,662** | **547,558** | 560,138 | train: 14,287 / dev: 1,654 / test: 1,721 |  |
| **Spanish** (`es`) | [`GSD`](#ud_spanish-gsd) | UD v1.0 | blog news reviews wiki | CC BY-SA 4.0 | **16,013** | **423,258** | 431,729 | train: 14,186 / dev: 1,400 / test: 427 |  |
| **Spanish** (`es`) | [`PUD`](#ud_spanish-pud) | UD v2.1 | news wiki | CC BY-SA 3.0 | **1,000** | **22,816** | 23,283 | test: 1,000 |  |
| **Spanish** (`es`) | [`COSER`](#ud_spanish-coser) | UD v2.14 | spoken | CC BY-SA 4.0 | **539** | **7,987** | 8,073 | test: 539 |  |

## Detailed Treebank Descriptions by Language

### Catalan (`ca`) — 1 treebank

*Tier 1: Core Modern · Ibero-Romance · Total v2.19: **16,678** sentences, **531,390** tokens, **547,262** syntactic words*

#### `UD_Catalan-AnCora`

Catalan data from the [AnCora](http://clic.ub.edu/corpus/) corpus.

- **Dimensions (UD v2.19)**: **16,678** sentences · **531,390** tokens · **547,262** syntactic words · **15,846** MWTs (train: 13,123 / dev: 1,709 / test: 1,846)
- **Metadata**: Maintainer: Daniel Zeman · Since: `UD v1.3` · Genre: `news` · License: `CC BY 4.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `not available` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Catalan-AnCora](https://github.com/UniversalDependencies/UD_Catalan-AnCora)

### French (`fr`) — 9 treebanks

*Tier 1: Core Modern · Gallo-Romance · Total v2.19: **32,000** sentences, **691,214** tokens, **708,485** syntactic words*

#### `UD_French-GSD`

The **UD_French-GSD** was converted in 2015 from the content head version of the universal dependency treebank v2.0 (https://github.com/ryanmcd/uni-dep-tb). It is updated since 2015 independently from the previous source.

- **Dimensions (UD v2.19)**: **16,342** sentences · **389,368** tokens · **400,203** syntactic words · **10,835** MWTs (train: 14,450 / dev: 1,476 / test: 416)
- **Metadata**: Maintainer: Marie-Catherine de Marneffe, Bruno Guillaume · Since: `UD v1.0` · Genre: `blog news reviews wiki` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `automatic with corrections` · UPOS `converted with corrections` · XPOS `not available` · Features `automatic with corrections` · Relations `converted with corrections`
- **Repository**: [https://github.com/UniversalDependencies/UD_French-GSD](https://github.com/UniversalDependencies/UD_French-GSD)

#### `UD_French-ALTS`

ALTS (AUTOMATED Sixteenth-century corpus) is a treebank of sixteenth-century legal French from Normandy and the Channel Islands.

- **Dimensions (UD v2.19)**: **2,026** sentences · **66,817** tokens · **68,088** syntactic words · **1,271** MWTs (train: 1,202 / dev: 154 / test: 670)
- **Metadata**: Maintainer: Natalia Romanova · Since: `UD v2.16` · Genre: `legal` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_French-ALTS](https://github.com/UniversalDependencies/UD_French-ALTS)

#### `UD_French-Sequoia`

**UD_French-Sequoia** is an automatic conversion of the [SUD_French-Sequoia](https://github.com/surfacesyntacticud/SUD_French-Sequoia) treebank, which comes from the former corpus [French Sequoia corpus](http://deep-sequoia.inria.fr).

- **Dimensions (UD v2.19)**: **3,099** sentences · **68,593** tokens · **70,502** syntactic words · **1,909** MWTs (train: 2,231 / dev: 412 / test: 456)
- **Metadata**: Maintainer: Bruno Guillaume · Since: `UD v2.0` · Genre: `wiki medical news nonfiction` · License: `LGPL-LR`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `not available` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_French-Sequoia](https://github.com/UniversalDependencies/UD_French-Sequoia)

#### `UD_French-ParisStories`

Paris Stories is a corpus of oral French collected and transcribed by Linguistics students from Sorbonne Nouvelle and corrected by students from the Plurital Master's Degree of Computational Linguistics ( Inalco, Paris Nanterre, Sorbonne Nouvelle) between 2017 and 2021. It contains monologues and dialogues from speakers living in the Parisian region.

- **Dimensions (UD v2.19)**: **2,776** sentences · **42,251** tokens · **42,775** syntactic words · **524** MWTs (train: 1,387 / dev: 692 / test: 697)
- **Metadata**: Maintainer: Sylvain Kahane (Kim Gerdes) · Since: `UD v2.9` · Genre: `spoken` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `not available` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_French-ParisStories](https://github.com/UniversalDependencies/UD_French-ParisStories)

#### `UD_French-Rhapsodie`

A Universal Dependencies corpus for spoken French.

- **Dimensions (UD v2.19)**: **3,209** sentences · **43,691** tokens · **44,231** syntactic words · **540** MWTs (train: 1,288 / dev: 1,081 / test: 840)
- **Metadata**: Maintainer: Sylvain Kahane (Kim Gerdes) · Since: `UD v2.2` · Genre: `spoken` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted with corrections` · XPOS `not available` · Features `not available` · Relations `converted with corrections`
- **Repository**: [https://github.com/UniversalDependencies/UD_French-Rhapsodie](https://github.com/UniversalDependencies/UD_French-Rhapsodie)

#### `UD_French-ParTUT`

UD_French-ParTUT is a conversion of a multilingual parallel treebank developed at the University of Turin, and consisting of a variety of text genres, including talks, legal texts and Wikipedia articles, among others.

- **Dimensions (UD v2.19)**: **1,020** sentences · **27,637** tokens · **28,580** syntactic words · **943** MWTs (train: 803 / dev: 107 / test: 110)
- **Metadata**: Maintainer: Manuela Sanguinetti · Since: `UD v2.0` · Genre: `legal news wiki` · License: `CC BY-NC-SA 4.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `converted from manual` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_French-ParTUT](https://github.com/UniversalDependencies/UD_French-ParTUT)

#### `UD_French-PUD`

This is a part of the Parallel Universal Dependencies (PUD) treebanks created for the [CoNLL 2017 shared task on Multilingual Parsing from Raw Text to Universal Dependencies](http://universaldependencies.org/conll17/).

- **Dimensions (UD v2.19)**: **1,000** sentences · **24,131** tokens · **24,726** syntactic words · **595** MWTs (test: 1,000)
- **Metadata**: Maintainer: Bruno Guillaume · Since: `UD v2.1` · Genre: `news wiki` · License: `CC BY-SA 3.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `converted from manual` · XPOS `not available` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_French-PUD](https://github.com/UniversalDependencies/UD_French-PUD)

#### `UD_French-FQB`

The corpus **UD_French-FQB** is an automatic conversion of the [French QuestionBank v1](http://alpage.inria.fr/Treebanks/FQB/), a corpus entirely made of questions.

- **Dimensions (UD v2.19)**: **2,289** sentences · **23,344** tokens · **23,896** syntactic words · **552** MWTs (test: 2,289)
- **Metadata**: Maintainer: Djamé Seddah · Since: `UD v2.4` · Genre: `nonfiction news` · License: `LGPL-LR`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `manual native` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_French-FQB](https://github.com/UniversalDependencies/UD_French-FQB)

#### `UD_French-PoitevinDIVITAL`

UD_French-PoitevinDIVITAL is a manually corrected treebank of Poitevin-Saintongeais consisting of sentences from several genres.

- **Dimensions (UD v2.19)**: **239** sentences · **5,382** tokens · **5,484** syntactic words · **102** MWTs (test: 239)
- **Metadata**: Maintainer: Marianne Vergez-Couret · Since: `UD v2.17` · Genre: `grammar-examples` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL](https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL)

### Middle French (`frm`) — 2 treebanks

*Tier 3: Historical · Gallo-Romance (Historical) · Total v2.19: **8,635** sentences, **162,332** tokens, **164,045** syntactic words*

#### `UD_Middle_French-ALTM`

Middle-French ALTM (AUTOMATED Legal Texts Medieval) is a treebank of medieval legal French from Normandy. Currently in contains one text, an extract from _Coutume, style et usage au temps des Échiquiers de Normandie_, dated 1425.

- **Dimensions (UD v2.19)**: **217** sentences · **6,953** tokens · **7,084** syntactic words · **131** MWTs (test: 217)
- **Metadata**: Maintainer: Natalia Romanova · Since: `UD v2.17` · Genre: `legal` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Middle_French-ALTM](https://github.com/UniversalDependencies/UD_Middle_French-ALTM)

#### `UD_Middle_French-PROFITEROLE`

UD_Middle_French-PROFITEROLE is the Middle French section of the PROFITEROLE corpus, the Old French section is UD_OLD_FRENCH-PROFITEROLE.

- **Dimensions (UD v2.19)**: **8,418** sentences · **155,379** tokens · **156,961** syntactic words · **1,582** MWTs (train: 6,362 / dev: 800 / test: 1,256)
- **Metadata**: Maintainer: Sophie Prévost · Since: `UD v2.13` · Genre: `fiction nonfiction` · License: `CC BY-NC-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `converted with corrections` · XPOS `manual native` · Features `automatic` · Relations `automatic with corrections`
- **Repository**: [https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE](https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE)

### Old French (`fro`) — 2 treebanks

*Tier 3: Historical · Gallo-Romance (Historical) · Total v2.19: **20,903** sentences, **252,826** tokens, **255,620** syntactic words*

#### `UD_Old_French-ALTM`

Old-French ALTM (AUTOMATED Legal Texts Medieval) is a treebank of medieval legal French from Normandy. Currently in contains one text, _Atiremens et jugiés d'eschequiers_, dated 1314.

- **Dimensions (UD v2.19)**: **553** sentences · **15,076** tokens · **15,285** syntactic words · **209** MWTs (test: 553)
- **Metadata**: Maintainer: Natalia Romanova · Since: `UD v2.17` · Genre: `legal` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Old_French-ALTM](https://github.com/UniversalDependencies/UD_Old_French-ALTM)

#### `UD_Old_French-PROFITEROLE`

UD_Old_French-PROFITEROLE is an expansion of the previous UD_Old_French-SRCMF (which was a conversion of (part of) the SRCMF corpus (Syntactic Reference Corpus of Medieval French [srcmf.org](http://srcmf.org/)).

- **Dimensions (UD v2.19)**: **20,350** sentences · **237,750** tokens · **240,335** syntactic words · **2,585** MWTs (train: 15,955 / dev: 2,143 / test: 2,252)
- **Metadata**: Maintainer: Sophie Prévost · Since: `UD v2.2` · Genre: `nonfiction legal poetry` · License: `CC BY-NC-SA 3.0`
- **Annotation Provenance**: Lemmas `automatic with corrections` · UPOS `converted with corrections` · XPOS `manual native` · Features `automatic` · Relations `automatic with corrections`
- **Repository**: [https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE](https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE)

### Galician (`gl`) — 3 treebanks

*Tier 1: Core Modern · Ibero-Romance · Total v2.19: **5,993** sentences, **171,322** tokens, **188,180** syntactic words*

#### `UD_Galician-TreeGal`

The Galician-TreeGal is a treebank for Galician developed at LyS Group (Universidade da Coruña) and at CiTIUS (Universidade de Santiago de Compostela).

- **Dimensions (UD v2.19)**: **1,000** sentences · **23,479** tokens · **25,548** syntactic words · **2,059** MWTs (train: 600 / test: 400)
- **Metadata**: Maintainer: Marcos Garcia · Since: `UD v1.4` · Genre: `news` · License: `LGPL-LR`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `manual native` · Features `converted with corrections` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Galician-TreeGal](https://github.com/UniversalDependencies/UD_Galician-TreeGal)

#### `UD_Galician-PUD`

The Galician PUD is a treebank for Galician developed at CiTIUS (Universidade de Santiago de Compostela). It follows the annotation guidelines of [Galician-TreeGal](https://github.com/UniversalDependencies/UD_Galician-TreeGal).

- **Dimensions (UD v2.19)**: **1,000** sentences · **21,832** tokens · **23,510** syntactic words · **1,672** MWTs (test: 1,000)
- **Metadata**: Maintainer: Marcos Garcia · Since: `UD v2.14` · Genre: `news wiki` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `manual native` · Features `automatic with corrections` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Galician-PUD](https://github.com/UniversalDependencies/UD_Galician-PUD)

#### `UD_Galician-CTG`

The Galician UD treebank is based on the automatic parsing of the Galician Technical Corpus (http://sli.uvigo.gal/CTG) created at the University of Vigo by the the TALG NLP research group.

- **Dimensions (UD v2.19)**: **3,993** sentences · **126,011** tokens · **139,122** syntactic words · **13,035** MWTs (train: 2,272 / dev: 860 / test: 861)
- **Metadata**: Maintainer: Xavier Gómez Guinovart · Since: `UD v1.3` · Genre: `medical legal nonfiction news` · License: `CC BY-NC-SA 3.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `manual native` · Features `not available` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Galician-CTG](https://github.com/UniversalDependencies/UD_Galician-CTG)

### Italian (`it`) — 11 treebanks

*Tier 1: Core Modern · Italo-Romance · Total v2.19: **43,771** sentences, **966,453** tokens, **1,026,408** syntactic words*

#### `UD_Italian-ISDT`

The Italian corpus annotated according to the UD annotation scheme was obtained by conversion from ISDT (Italian Stanford Dependency Treebank), released for the dependency parsing shared task of Evalita-2014 (Bosco et al. 2014).

- **Dimensions (UD v2.19)**: **14,167** sentences · **278,424** tokens · **298,338** syntactic words · **19,888** MWTs (train: 13,121 / dev: 564 / test: 482)
- **Metadata**: Maintainer: Maria Simi · Since: `UD v1.0` · Genre: `legal news wiki` · License: `CC BY-NC-SA 3.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `manual native` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-ISDT](https://github.com/UniversalDependencies/UD_Italian-ISDT)

#### `UD_Italian-VIT`

The UD_Italian-VIT corpus was obtained by conversion from VIT (Venice Italian Treebank), developed at the Laboratory of Computational Linguistics of the Università Ca' Foscari in Venice (Delmonte et al. 2007; Delmonte 2009; http://rondelmo.it/resource/VIT/Browser-VIT/index.htm).

- **Dimensions (UD v2.19)**: **10,087** sentences · **259,625** tokens · **280,152** syntactic words · **20,517** MWTs (train: 8,277 / dev: 743 / test: 1,067)
- **Metadata**: Maintainer: Maria Simi · Since: `UD v2.4` · Genre: `nonfiction news` · License: `CC BY-NC-SA 3.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `manual native` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-VIT](https://github.com/UniversalDependencies/UD_Italian-VIT)

#### `UD_Italian-Old`

Italian-Old is a treebank containing **Dante Alighieri's Comedy** (composed between approximately 1306 and 1321), based on the 1994 Petrocchi edition and taken from the [**DanteSearch corpus**](https://dantesearch.dantenetwork.it), originally created at the University of Pisa, Italy. It is a treebank of Old Italian, specifically Florentine.

- **Dimensions (UD v2.19)**: **3,419** sentences · **119,060** tokens · **122,024** syntactic words · **2,936** MWTs (train: 2,774 / dev: 308 / test: 337)
- **Metadata**: Maintainer: Claudia Corbetta · Since: `UD v2.13` · Genre: `poetry` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `converted with corrections` · UPOS `converted with corrections` · XPOS `automatic` · Features `converted with corrections` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-Old](https://github.com/UniversalDependencies/UD_Italian-Old)

#### `UD_Italian-KIParlaForest`

The KIParla Forest treebank is a treebank of spoken Italian based on the [KIParla Corpus](https://kiparla.it/)

- **Dimensions (UD v2.19)**: **2,481** sentences · **23,943** tokens · **24,704** syntactic words · **757** MWTs (train: 1,211 / dev: 141 / test: 1,129)
- **Metadata**: Maintainer: Ludovica Pannitto · Since: `UD v2.17` · Genre: `spoken` · License: `CC BY-NC-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-KIParlaForest](https://github.com/UniversalDependencies/UD_Italian-KIParlaForest)

#### `UD_Italian-Valico`

Manually corrected Treebank of Learner Italian drawn from the Valico corpus and correspondent corrected sentences.

- **Dimensions (UD v2.19)**: **398** sentences · **6,508** tokens · **6,784** syntactic words · **273** MWTs (test: 398)
- **Metadata**: Maintainer: Elisa Di Nuovo · Since: `UD v2.8` · Genre: `learner-essays` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `manual native` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-Valico](https://github.com/UniversalDependencies/UD_Italian-Valico)

#### `UD_Italian-ParlaMint`

ParlaMint-It is a collection of transcriptions of parliamentary sessions of the Italian Senate annotated in Universal Dependencies. The corpus is part of a larger multilingual collection of parliamentary transcripts built during the ParlaMint project (https://www.clarin.eu/parlamint).

- **Dimensions (UD v2.19)**: **701** sentences · **19,141** tokens · **20,460** syntactic words · **1,317** MWTs (train: 326 / test: 375)
- **Metadata**: Maintainer: Chiara Alzetta · Since: `UD v2.11` · Genre: `government legal` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-ParlaMint](https://github.com/UniversalDependencies/UD_Italian-ParlaMint)

#### `UD_Italian-ParTUT`

UD_Italian-ParTUT is a conversion of a multilingual parallel treebank developed at the University of Turin, and consisting of a variety of text genres, including talks, legal texts and Wikipedia articles, among others.

- **Dimensions (UD v2.19)**: **2,090** sentences · **51,614** tokens · **55,558** syntactic words · **3,943** MWTs (train: 1,781 / dev: 156 / test: 153)
- **Metadata**: Maintainer: Manuela Sanguinetti · Since: `UD v2.0` · Genre: `legal news wiki` · License: `CC BY-NC-SA 4.0`
- **Annotation Provenance**: Lemmas `converted with corrections` · UPOS `converted with corrections` · XPOS `converted with corrections` · Features `converted with corrections` · Relations `converted with corrections`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-ParTUT](https://github.com/UniversalDependencies/UD_Italian-ParTUT)

#### `UD_Italian-TWITTIRO`

TWITTIRÒ-UD is a collection of ironic Italian tweets annotated in Universal Dependencies. The treebank can be exploited for the training of NLP systems to enhance their performance on social media texts, and in particular, for irony detection purposes.

- **Dimensions (UD v2.19)**: **1,424** sentences · **28,384** tokens · **29,602** syntactic words · **1,213** MWTs (train: 1,138 / dev: 144 / test: 142)
- **Metadata**: Maintainer: Alessandra T. Cignarella · Since: `UD v2.5` · Genre: `social` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `manual native` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-TWITTIRO](https://github.com/UniversalDependencies/UD_Italian-TWITTIRO)

#### `UD_Italian-PoSTWITA`

PoSTWITA-UD is a collection of Italian tweets annotated in Universal Dependencies that can be exploited for the training of NLP systems to enhance their performance on social media texts.

- **Dimensions (UD v2.19)**: **6,712** sentences · **119,334** tokens · **124,515** syntactic words · **5,153** MWTs (train: 5,368 / dev: 670 / test: 674)
- **Metadata**: Maintainer: Manuela Sanguinetti · Since: `UD v2.1` · Genre: `social` · License: `CC BY-NC-SA 4.0`
- **Annotation Provenance**: Lemmas `automatic with corrections` · UPOS `converted with corrections` · XPOS `automatic with corrections` · Features `automatic with corrections` · Relations `automatic with corrections`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-PoSTWITA](https://github.com/UniversalDependencies/UD_Italian-PoSTWITA)

#### `UD_Italian-PUD`

This is a part of the Parallel Universal Dependencies (PUD) treebanks created for the [CoNLL 2017 shared task on Multilingual Parsing from Raw Text to Universal Dependencies](http://universaldependencies.org/conll17/).

- **Dimensions (UD v2.19)**: **1,000** sentences · **22,183** tokens · **23,783** syntactic words · **1,598** MWTs (test: 1,000)
- **Metadata**: Maintainer: Daniel Zeman · Since: `UD v2.1` · Genre: `news wiki` · License: `CC BY-SA 3.0`
- **Annotation Provenance**: Lemmas `automatic` · UPOS `converted from manual` · XPOS `not available` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-PUD](https://github.com/UniversalDependencies/UD_Italian-PUD)

#### `UD_Italian-MarkIT`

The MarkIT resource contains around 800 sentences extracted from students' essays manually annotated with syntactic depencendies. The treebank covers seven types of marked constructions, plus some ambiguous sentences whose syntax can be wrongly classified as marked.

- **Dimensions (UD v2.19)**: **1,292** sentences · **38,237** tokens · **40,488** syntactic words · **2,246** MWTs (train: 611 / dev: 341 / test: 340)
- **Metadata**: Maintainer: Alessio Palmero Aprosio · Since: `UD v2.10` · Genre: `grammar-examples` · License: `CC BY 4.0`
- **Annotation Provenance**: Lemmas `automatic with corrections` · UPOS `automatic with corrections` · XPOS `automatic with corrections` · Features `automatic with corrections` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Italian-MarkIT](https://github.com/UniversalDependencies/UD_Italian-MarkIT)

### Ligurian (`lij`) — 1 treebank

*Tier 2: Regional Modern · Italo-Romance (Gallo-Italic) · Total v2.19: **316** sentences, **6,568** tokens, **6,911** syntactic words*

#### `UD_Ligurian-GLT`

The Genoese Ligurian Treebank is a small, manually annotated collection of contemporary Ligurian prose. The focus of the treebank is written Genoese, the koiné variety of Ligurian which is associated with today's literary, journalistic and academic ligurophone sphere.

- **Dimensions (UD v2.19)**: **316** sentences · **6,568** tokens · **6,911** syntactic words · **338** MWTs (train: 20 / test: 296)
- **Metadata**: Maintainer: Stefano Lusito · Since: `UD v2.9` · Genre: `nonfiction fiction news wiki bible spoken grammar-examples` · License: `C-UDA 1.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Ligurian-GLT](https://github.com/UniversalDependencies/UD_Ligurian-GLT)

### Occitan (`oc`) — 1 treebank

*Tier 2: Regional Modern · Gallo-Romance · Total v2.19: **1,522** sentences, **25,121** tokens, **25,619** syntactic words*

#### `UD_Occitan-TTB`

Tolosa Treebank was developed as part of the EFA 227/16 LINGUATEC Project, financed by the POCTEFA Interreg European funds. It includes data from literature, newspapers, encyclopedia, scientific papers and web blogs.

- **Dimensions (UD v2.19)**: **1,522** sentences · **25,121** tokens · **25,619** syntactic words · **498** MWTs (train: 830 / dev: 79 / test: 613)
- **Metadata**: Maintainer: Aleksandra Miletić · Since: `UD v2.16` · Genre: `fiction nonfiction news` · License: `CC BY-NC-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `manual native` · Features `not available` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Occitan-TTB](https://github.com/UniversalDependencies/UD_Occitan-TTB)

### Old Occitan (`pro`) — 2 treebanks

*Tier 3: Historical · Gallo-Romance (Historical) · Total v2.19: **3,843** sentences, **107,823** tokens, **110,225** syntactic words*

#### `UD_Old_Occitan-CronOc`

This is the first version of the CronOc (Corpus of Occitan Chronicles), created as part of [BREAKTHROUGH project](https://crisco.unicaen.fr/projet-breakthrough/).

- **Dimensions (UD v2.19)**: **1,848** sentences · **36,828** tokens · **37,227** syntactic words · **399** MWTs (train: 1,229 / dev: 167 / test: 452)
- **Metadata**: Maintainer: Natalia Romanova · Since: `UD v2.19` · Genre: `fiction` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc](https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc)

#### `UD_Old_Occitan-CorAG`

UD_Old_Occitan-CorAG (Corpus de l'Ancien Gascon) is a corpus of medieval and early modern legal texts in Gascon, a variety of Old Occitan. The texts were digitized from existing editions and subsequently manually annotated in Universal Dependencies (PoS, functions and some morphological features).

- **Dimensions (UD v2.19)**: **1,995** sentences · **70,995** tokens · **72,998** syntactic words · **2,003** MWTs (train: 1,611 / dev: 145 / test: 239)
- **Metadata**: Maintainer: Natalia Romanova · Since: `UD v2.16` · Genre: `legal` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `not available` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG](https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG)

### Portuguese (`pt`) — 10 treebanks

*Tier 1: Core Modern · Ibero-Romance · Total v2.19: **86,516** sentences, **1,565,494** tokens, **1,684,269** syntactic words*

#### `UD_Portuguese-Bosque`

This Universal Dependencies (UD) Portuguese treebank is based on the Constraint Grammar converted version of the Bosque, which is part of the Floresta Sintá(c)tica treebank. It contains both European (CETEMPúblico) and Brazilian (CETENFolha) variants.

- **Dimensions (UD v2.19)**: **9,357** sentences · **210,958** tokens · **227,827** syntactic words · **16,868** MWTs (train: 7,018 / dev: 1,172 / test: 1,167)
- **Metadata**: Maintainer: Alexandre Rademaker · Since: `UD v1.2` · Genre: `news` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `converted with corrections` · UPOS `converted with corrections` · XPOS `manual native` · Features `converted with corrections` · Relations `converted with corrections`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-Bosque](https://github.com/UniversalDependencies/UD_Portuguese-Bosque)

#### `UD_Portuguese-GSD`

The Brazilian Portuguese UD is converted from the [Google Universal Dependency Treebank v2.0 (legacy)](https://github.com/ryanmcd/uni-dep-tb).

- **Dimensions (UD v2.19)**: **12,020** sentences · **296,169** tokens · **318,666** syntactic words · **22,497** MWTs (train: 9,616 / dev: 1,204 / test: 1,200)
- **Metadata**: Maintainer: Alexandre Rademaker · Since: `UD v1.3` · Genre: `blog news` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `automatic` · UPOS `converted from manual` · XPOS `automatic` · Features `automatic` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-GSD](https://github.com/UniversalDependencies/UD_Portuguese-GSD)

#### `UD_Portuguese-PUD`

This is a part of the Parallel Universal Dependencies (PUD) treebanks created for the [CoNLL 2017 shared task on Multilingual Parsing from Raw Text to Universal Dependencies](http://universaldependencies.org/conll17/).

- **Dimensions (UD v2.19)**: **1,000** sentences · **21,917** tokens · **23,407** syntactic words · **1,490** MWTs (test: 1,000)
- **Metadata**: Maintainer: Daniel Zeman · Since: `UD v2.1` · Genre: `news wiki` · License: `CC BY-SA 3.0`
- **Annotation Provenance**: Lemmas `automatic with corrections` · UPOS `converted from manual` · XPOS `not available` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-PUD](https://github.com/UniversalDependencies/UD_Portuguese-PUD)

#### `UD_Portuguese-CINTIL`

CINTIL-UDep is a dependency bank of Portuguese that is treebanked with Universal Dependencies. It contains over 38K annotated sentences (and 476K tokens), of mostly newspaper text.

- **Dimensions (UD v2.19)**: **38,400** sentences · **441,991** tokens · **475,860** syntactic words · **33,865** MWTs (train: 30,720 / dev: 3,840 / test: 3,840)
- **Metadata**: Maintainer: João Silva · Since: `UD v2.11` · Genre: `news fiction nonfiction grammar-examples` · License: `CC BY-NC-ND 4.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `manual native` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-CINTIL](https://github.com/UniversalDependencies/UD_Portuguese-CINTIL)

#### `UD_Portuguese-PetroGold`

UD_Portuguese-PetroGold is a fully revised treebank which consists of academic texts from the oil & gas domain in Brazilian Portuguese.

- **Dimensions (UD v2.19)**: **8,946** sentences · **232,333** tokens · **250,605** syntactic words · **18,272** MWTs (train: 7,170 / dev: 737 / test: 1,039)
- **Metadata**: Maintainer: Elvis de Souza · Since: `UD v2.11` · Genre: `academic` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-PetroGold](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold)

#### `UD_Portuguese-Porttinari`

Porttinari-base [(Duran et al., 2023)](https://sol.sbc.org.br/index.php/stil/article/view/25443/25264) is the journalistic portion of Porttinari (which stands for “PORTuguese Treebank”), which shall be a large multigenre treebank for Portuguese [(Pardo et al., 2021)](https://sol.sbc.org.br/index.php/stil/article/view/17778/17612), following the "Universal Dependencies" international grammar framework [(de Marneffe et al., 2021)](https://aclanthology.org/2021.cl-2.11/).

- **Dimensions (UD v2.19)**: **8,418** sentences · **157,490** tokens · **168,080** syntactic words · **10,590** MWTs (train: 5,893 / dev: 842 / test: 1,683)
- **Metadata**: Maintainer: Thiago A. S. Pardo · Since: `UD v2.13` · Genre: `news` · License: `CC BY 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-Porttinari](https://github.com/UniversalDependencies/UD_Portuguese-Porttinari)

#### `UD_Portuguese-PortJur`

The legal portion of [Porttinari](https://sites.google.com/icmc.usp.br/poetisa/resources-and-tools), which includes public law texts produced by the judiciary (mainly summaries) and the legislature (laws), including widely known laws in Brazil, as Henry Borel law, Internet Civil Rights law, Maria da Penha law, Copyright law, Agrarian Reform law, Elderly Persons statute and Child and Adolescent statute.

- **Dimensions (UD v2.19)**: **2,005** sentences · **91,859** tokens · **101,298** syntactic words · **9,436** MWTs (train: 1,403 / dev: 201 / test: 401)
- **Metadata**: Maintainer: Thiago A. S. Pardo · Since: `UD v2.19` · Genre: `legal` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-PortJur](https://github.com/UniversalDependencies/UD_Portuguese-PortJur)

#### `UD_Portuguese-Alienista`

The book [The Alienist](https://pt.wikipedia.org/wiki/O_Alienista) annotated, part of the literary portion of [Porttinari](https://sites.google.com/icmc.usp.br/poetisa/resources-and-tools).

- **Dimensions (UD v2.19)**: **801** sentences · **19,175** tokens · **20,728** syntactic words · **1,549** MWTs (train: 401 / test: 400)
- **Metadata**: Maintainer: Thiago A. S. Pardo · Since: `UD v2.19` · Genre: `fiction` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-Alienista](https://github.com/UniversalDependencies/UD_Portuguese-Alienista)

#### `UD_Portuguese-PPrincipe`

The book [The Little Prince](https://pt.wikipedia.org/wiki/Le_Petit_Prince) annotated, part of the literary portion of [Porttinari](https://sites.google.com/icmc.usp.br/poetisa/resources-and-tools).

- **Dimensions (UD v2.19)**: **1,527** sentences · **16,026** tokens · **16,800** syntactic words · **774** MWTs (test: 1,527)
- **Metadata**: Maintainer: Thiago A. S. Pardo · Since: `UD v2.19` · Genre: `fiction` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe](https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe)

#### `UD_Portuguese-DANTEStocks`

DANTEStocks (Di Felippo et al., 2024) is a collection of Brazilian Portuguese tweets on the stock market domain that is part of Porttinari (“PORTuguese Treebank”), which shall be a large multigenre treebank for Portuguese (Pardo et al., 2021), following the "Universal Dependencies" framework (de Marneffe et al., 2021).

- **Dimensions (UD v2.19)**: **4,042** sentences · **77,576** tokens · **80,998** syntactic words · **3,422** MWTs (train: 3,040 / dev: 501 / test: 501)
- **Metadata**: Maintainer: Ariani Di Felippo, Norton Trevisan Roman, Bryan Khelven da Silva Barbosa · Since: `UD v2.15` · Genre: `social` · License: `CC BY 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks](https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks)

### Romanian (`ro`) — 3 treebanks

*Tier 1: Core Modern · Eastern Romance · Total v2.19: **40,430** sentences, **936,920** tokens, **936,920** syntactic words*

#### `UD_Romanian-RRT`

The Romanian UD treebank (called RoRefTrees) (Barbu Mititelu et al., 2016) is the reference treebank in UD format for standard Romanian.

- **Dimensions (UD v2.19)**: **9,524** sentences · **218,464** tokens · **218,464** syntactic words · **0** MWTs (train: 8,043 / dev: 752 / test: 729)
- **Metadata**: Maintainer: Verginica Barbu Mititelu · Since: `UD v1.2` · Genre: `wiki legal news fiction medical nonfiction academic` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `automatic` · UPOS `converted with corrections` · XPOS `automatic` · Features `converted with corrections` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Romanian-RRT](https://github.com/UniversalDependencies/UD_Romanian-RRT)

#### `UD_Romanian-SiMoNERo`

SiMoNERo is a medical corpus of contemporary Romanian.

- **Dimensions (UD v2.19)**: **4,681** sentences · **146,020** tokens · **146,020** syntactic words · **0** MWTs (train: 3,747 / dev: 443 / test: 491)
- **Metadata**: Maintainer: Maria Mitrofan, Verginica Barbu Mititelu · Since: `UD v2.5` · Genre: `medical` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `manual native` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo](https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo)

#### `UD_Romanian-Nonstandard`

The Romanian Non-standard UD treebank (called UAIC-RoDia) is based on UAIC-RoDia Treebank. UAIC-RoDia = ISLRN 156-635-615-024-0

- **Dimensions (UD v2.19)**: **26,225** sentences · **572,436** tokens · **572,436** syntactic words · **0** MWTs (train: 24,121 / dev: 1,052 / test: 1,052)
- **Metadata**: Maintainer: Cătălina Mărănduc, Cenel-Augusto Perez, Victoria Bobicev · Since: `UD v2.1` · Genre: `bible poetry` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `manual native` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Romanian-Nonstandard](https://github.com/UniversalDependencies/UD_Romanian-Nonstandard)

### Sardinian (`sc`) — 1 treebank

*Tier 2: Regional Modern · Sardinian · Total v2.19: **341** sentences, **7,944** tokens, **7,952** syntactic words*

#### `UD_Sardinian-ContSar`

UD ContSar is a novel treebank of contemporary Sardinia.

- **Dimensions (UD v2.19)**: **341** sentences · **7,944** tokens · **7,952** syntactic words · **8** MWTs (test: 341)
- **Metadata**: Maintainer: Luigi Talamo · Since: `UD v2.19` · Genre: `fiction wiki legal` · License: `CC BY-NC-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Sardinian-ContSar](https://github.com/UniversalDependencies/UD_Sardinian-ContSar)

### Sicilian (`scn`) — 1 treebank

*Tier 2: Regional Modern · Italo-Romance (Extreme Southern) · Total v2.19: **505** sentences, **10,932** tokens, **11,204** syntactic words*

#### `UD_Sicilian-STB`

The Sicilian Treebank is a small parallel corpus of Sicilian texts, automatically parsed and then manually revised, with Italian translations. It includes both contemporary and folkloric materials. The main focus is documenting typical morphosyntactic features of the written Sicilian.

- **Dimensions (UD v2.19)**: **505** sentences · **10,932** tokens · **11,204** syntactic words · **265** MWTs (test: 505)
- **Metadata**: Maintainer: Cristina Bosco · Since: `UD v2.17` · Genre: `fiction` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Sicilian-STB](https://github.com/UniversalDependencies/UD_Sicilian-STB)

### Spanish (`es`) — 4 treebanks

*Tier 1: Core Modern · Ibero-Romance · Total v2.19: **35,214** sentences, **1,001,619** tokens, **1,023,223** syntactic words*

#### `UD_Spanish-AnCora`

Spanish data from the [AnCora](http://clic.ub.edu/corpus/) corpus.

- **Dimensions (UD v2.19)**: **17,662** sentences · **547,558** tokens · **560,138** syntactic words · **12,558** MWTs (train: 14,287 / dev: 1,654 / test: 1,721)
- **Metadata**: Maintainer: Daniel Zeman · Since: `UD v1.3` · Genre: `news` · License: `CC BY 4.0`
- **Annotation Provenance**: Lemmas `converted from manual` · UPOS `converted from manual` · XPOS `not available` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Spanish-AnCora](https://github.com/UniversalDependencies/UD_Spanish-AnCora)

#### `UD_Spanish-GSD`

The Spanish UD is converted from the content head version of the [universal dependency treebank v2.0 (legacy)](https://github.com/ryanmcd/uni-dep-tb).

- **Dimensions (UD v2.19)**: **16,013** sentences · **423,258** tokens · **431,729** syntactic words · **8,455** MWTs (train: 14,186 / dev: 1,400 / test: 427)
- **Metadata**: Maintainer: Daniel Zeman · Since: `UD v1.0` · Genre: `blog news reviews wiki` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `automatic` · UPOS `converted from manual` · XPOS `not available` · Features `automatic` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Spanish-GSD](https://github.com/UniversalDependencies/UD_Spanish-GSD)

#### `UD_Spanish-PUD`

This is a part of the Parallel Universal Dependencies (PUD) treebanks created for the [CoNLL 2017 shared task on Multilingual Parsing from Raw Text to Universal Dependencies](http://universaldependencies.org/conll17/).

- **Dimensions (UD v2.19)**: **1,000** sentences · **22,816** tokens · **23,283** syntactic words · **467** MWTs (test: 1,000)
- **Metadata**: Maintainer: Daniel Zeman · Since: `UD v2.1` · Genre: `news wiki` · License: `CC BY-SA 3.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `converted from manual` · XPOS `manual native` · Features `converted from manual` · Relations `converted from manual`
- **Repository**: [https://github.com/UniversalDependencies/UD_Spanish-PUD](https://github.com/UniversalDependencies/UD_Spanish-PUD)

#### `UD_Spanish-COSER`

The COSER UD Treebank (COSER-UD) is the first syntactically annotated corpus of spoken Spanish, based on a sample of the "Corpus Oral y Sonoro del Español Rural" (COSER; Fernández-Ordóñez 2005-present), meaning the "Audible Corpus of Spoken Rural Spanish".

- **Dimensions (UD v2.19)**: **539** sentences · **7,987** tokens · **8,073** syntactic words · **85** MWTs (test: 539)
- **Metadata**: Maintainer: Johnatan Bonilla · Since: `UD v2.14` · Genre: `spoken` · License: `CC BY-SA 4.0`
- **Annotation Provenance**: Lemmas `manual native` · UPOS `manual native` · XPOS `not available` · Features `manual native` · Relations `manual native`
- **Repository**: [https://github.com/UniversalDependencies/UD_Spanish-COSER](https://github.com/UniversalDependencies/UD_Spanish-COSER)

