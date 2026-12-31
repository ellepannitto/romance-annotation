# Treebank & UD Docs Issue Tracker

[← Incubator Overview](/incubator/) · [1.1 Tokenization Draft](/incubator/01-tokenization) · [1.1 Empirical Audit](/ud-structure/audits/01-tokenization)

Tracker of concrete **tokenization, MWT, and documentation bugs** found across the 51 curated Romance UD v2.19 treebanks. Each entry includes a **one-click copyable Markdown issue draft** with a short introductory sentence and **exact GitHub permalinks** (`blob/<commit>/<file>#L...`) ready to paste into the corresponding `UniversalDependencies/*` repository.

*(Status legend: `To open` (external repo) · `Internal fix` (maintained by our team) · `Opened` · `Fixed` · `Won't fix`. When opening an issue, paste its GitHub URL into the table below.)*

---

## Summary Checklist (Section 1.1 — Tokenization)

| # | Target Repository | Maintainer / Ownership | Section | Bug Summary | Occurrences | Status | Issue URL |
|---|---|---|---|---|---:|---|---|
| 1 | [`UD_Galician-TreeGal`](https://github.com/UniversalDependencies/UD_Galician-TreeGal/issues) | External (Marcos Garcia) | `1.1` | Trailing `:` attached to `PROPN` (`Cunqueiro:`) + 22 MWTs containing `PUNCT` | 1 + 22 | `Opened` | [#3 ↗](https://github.com/UniversalDependencies/UD_Galician-TreeGal/issues/3) |
| 2 | [`UD_Galician-CTG`](https://github.com/UniversalDependencies/UD_Galician-CTG/issues) | External (Xavier Gómez Guinovart) | `1.1` | Trailing `).` attached to URL + 15 unsplit 2nd-article forms | 1 + 15 | `Opened` | [#3 ↗](https://github.com/UniversalDependencies/UD_Galician-CTG/issues/3) |
| 3 | [`UD_Spanish-AnCora`](https://github.com/UniversalDependencies/UD_Spanish-AnCora/issues) | External (Daniel Zeman) | `1.1` | MWT wrapping quotes (`'matarte'`) | 1 | `Opened` | [#97 ↗](https://github.com/UniversalDependencies/UD_Spanish-AnCora/issues/97) |
| 4 | [`UD_Portuguese-PetroGold`](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/issues) | External (Elvis de Souza / Cláudia Freitas) | `1.1` | Unsplit `e/ou`; false MWTs (`delta`/`nula`); corrupt MWTs (`Potiguar-Ceará`/`líquido-gás`); `SCONJ+DET`; `d'água` unsplit | 34 + 9 + 2 + 6 + 24 | `To open` | — |
| 5 | [`UD_Portuguese-CINTIL`](https://github.com/UniversalDependencies/UD_Portuguese-CINTIL/issues) | External (João Silva / António Branco) | `1.1` | Trailing `_` on `ADP` MWT subtokens; residual `-` on enclitics; `noutros` `ADP+ADJ` | 32,116 + 1,752 + 41 | `To open` | — |
| 6 | [`UD_Portuguese-GSD`](https://github.com/UniversalDependencies/UD_Portuguese-GSD/issues) | External (Alexandre Rademaker) | `1.1` | `VERB+PART` `se`; `ADP+NUM` `dum`/`num`; `SCONJ+DET`; `d'água` split without MWT | 125 + 45 + 22 + 4 | `To open` | — |
| 7 | [`UD_Portuguese-Bosque`](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/issues) | External (Alexandre Rademaker) | `1.1` | `SCONJ+DET`; `ADP+NUM` `dum`/`num`; unsplit `e/ou`; `d'Água` unsplit | 93 + 7 + 3 + 1 | `To open` | — |
| 8 | [`UD_Portuguese-PortJur`](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/issues) | External (Thiago Pardo / Magali Duran) | `1.1` | Unsplit `e/ou`; `D'Água` unsplit | 9 + 1 | `To open` | — |
| 9 | [`UD_Portuguese-DANTEStocks`](https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks/issues) | External (Ariani Di Felippo / Norton Roman) | `1.1` | Slash form `c/`; `ADP+NUM` `num`; `d'água` MWT | 134 + 2 + 1 | `To open` | — |
| 10 | [`UD_Portuguese-PPrincipe`](https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe/issues) | External (Thiago Pardo / Magali Duran) | `1.1` | `ADP+NUM` `num`; `d'água` MWT | 5 + 1 | `To open` | — |
| 11 | [`UD_Portuguese-Porttinari`](https://github.com/UniversalDependencies/UD_Portuguese-Porttinari/issues) | External (Thiago Pardo / Magali Duran) | `1.1` | `ADP+NUM` `num`/`numa` | 3 | `To open` | — |
| 12 | [`UD_Old_Occitan-CorAG`](https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG/issues) | **Team — Natasha** | `1.1` | Synthetic hyphens in unhyphenated MWTs (`del → de- + -lo`) | 1,597 | `Internal fix` | — |
| 13 | [`UD_Old_Occitan-CronOc`](https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc/issues) | **Team — Natasha** | `1.1` | Missing `SpaceAfter=No` on trailing-apostrophe proclitics | 746 | `Internal fix` | — |
| 14 | [`UD_Italian-Old`](https://github.com/UniversalDependencies/UD_Italian-Old/issues) | External (Claudia Corbetta / Marco Passarotti) | `1.1` | Standalone `'` in MWT; plural `a'`/`de'` expanded to `il`; inverted `nei → il + in`; `sen` `PRON+ADV` | 7 + 154 + 1 + 19 | `To open` | — |
| 15 | [`UD_Italian-ISDT`](https://github.com/UniversalDependencies/UD_Italian-ISDT/issues) | External (Maria Simi / Cristina Bosco) | `1.1` | Locative enclitic `vi` tagged `ADV` (`VERB+ADV`) inside MWTs | 15 | `To open` | — |
| 16 | [`UD_Italian-KIParlaForest`](https://github.com/UniversalDependencies/UD_Italian-KIParlaForest/issues) | **Team — Ludovica** | `1.1` | Corrupt MWT (`dal → il + traffico`) | 1 | `Internal fix` | — |
| 17 | [`UD_Italian-MarkIT`](https://github.com/UniversalDependencies/UD_Italian-MarkIT/issues) | External (Alessio Palmero Aprosio / Teresa Paccosi) | `1.1` | Missing `SpaceAfter=No` on trailing-apostrophe proclitics | 940 | `To open` | — |
| 18 | [`UD_Sardinian-ContSar`](https://github.com/UniversalDependencies/UD_Sardinian-ContSar/issues) | External (Luigi Talamo / Nicoletta Puddu) | `1.1` | Locative enclitic `nci` tagged `ADV` (`intrendinci → intrendi + nci`) | 1 | `To open` | — |
| 19 | [`UD_French-ALTS`](https://github.com/UniversalDependencies/UD_French-ALTS/issues) | **Team — Natasha** | `1.1` | Missing `SpaceAfter=No` on trailing-apostrophe proclitics | 779 | `Internal fix` | — |
| 20 | [`UD_Old_French-ALTM`](https://github.com/UniversalDependencies/UD_Old_French-ALTM/issues) | **Team — Natasha** | `1.1` | Missing `SpaceAfter=No` on trailing-apostrophe proclitics | 424 | `Internal fix` | — |
| 21 | [`UD_Middle_French-ALTM`](https://github.com/UniversalDependencies/UD_Middle_French-ALTM/issues) | **Team — Natasha** | `1.1` | Missing `SpaceAfter=No` on trailing-apostrophe proclitics | 180 | `Internal fix` | — |
| 22 | [`UD_Romanian-Nonstandard`](https://github.com/UniversalDependencies/UD_Romanian-Nonstandard/issues) | External (Cătălina Mărănduc / Cenel-Augusto Perez) | `1.1` | Inconsistent hyphen attachment (`s- + au` vs. `s + -au`) | 1,082 vs. 707 | `To open` | — |
| 23 | [`UniversalDependencies/docs`](https://github.com/UniversalDependencies/docs/issues) | External / UD Docs PR | `1.1` | Stale/contradictory language tokenization docs (`gl`, `it`, `fro`, `ro`, `pt`) | 5 pages | `To open` | — |

---

## Copyable GitHub Issue Drafts (with Permalinks)

### Galician (`gl`)

#### 1. `UD_Galician-TreeGal` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Galician-TreeGal/issues/new)

**Suggested title:** `Tokenization: MWTs containing PUNCT (22 cases) and attached trailing colon on PROPN`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed two tokenization issues in `UD_Galician-TreeGal`:

1. **Attached trailing punctuation on a `PROPN` (1 occurrence):**
   - `Cunqueiro:` should be split into `Cunqueiro` (`SpaceAfter=No`) + `:` (`PUNCT`):
     - [`gl_treegal-ud-test.conllu` (`sent_id = 612`)](https://github.com/UniversalDependencies/UD_Galician-TreeGal/blob/7a8e6b60cadd3a190aa4447b8c41c408a45eed6b/gl_treegal-ud-test.conllu#L7513-L7596)

2. **Multiword tokens (`i-j` lines) used to detach adjacent `PUNCT` (22 occurrences):**
   - Adjacent punctuation marks (quotes, exclamation marks, brackets, hyphens) are wrapped inside MWTs instead of being tokenized directly as standalone `PUNCT` tokens with `SpaceAfter=No`. Examples:
     - `¡Meu → ¡[PUNCT] + meu[DET]` and `Deus! → Deus[PROPN] + ![PUNCT]` in [`gl_treegal-ud-test.conllu` (`sent_id = 72`)](https://github.com/UniversalDependencies/UD_Galician-TreeGal/blob/7a8e6b60cadd3a190aa4447b8c41c408a45eed6b/gl_treegal-ud-test.conllu#L1013-L1020)
     - `Galego-Partido → Galego[ADJ] + -[PUNCT] + Partido[NOUN]` in [`gl_treegal-ud-test.conllu` (`sent_id = 235`)](https://github.com/UniversalDependencies/UD_Galician-TreeGal/blob/7a8e6b60cadd3a190aa4447b8c41c408a45eed6b/gl_treegal-ud-test.conllu#L2844-L2879)

Thanks a lot for maintaining the treebank!
```

---

#### 2. `UD_Galician-CTG` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Galician-CTG/issues/new)

**Suggested title:** `Tokenization: trailing punctuation attached to URL and 15 unsplit second-article contractions`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed two minor tokenization issues in `UD_Galician-CTG`:

1. **Trailing punctuation attached to a URL (1 occurrence):**
   - `http://www.quitandwin.org).` (`PROPN`) has closing parenthesis and period attached instead of tokenized as separate `PUNCT` tokens (`SpaceAfter=No`):
     - [`gl_ctg-ud-train.conllu` (`sent_id = train-1039`)](https://github.com/UniversalDependencies/UD_Galician-CTG/blob/91d3bc6e26e938873f597401f2c43a7913acc3b2/gl_ctg-ud-train.conllu#L42849-L42887)

2. **Unsplit second-form-of-the-article contractions (15 occurrences vs. 280 split MWTs):**
   - While `UD_Galician-CTG` consistently splits 280 cliticized second-article forms via MWT (e.g., `desenvolve-lo → desenvolver + o`, `tódolos → todos + os`, `ve-las → ver + as`), 15 forms remain unsplit (and most are mistagged `NOUN`/`PROPN`/`ADJ`, breaking the sentence parse): `terémo-la`, `mostrámo-lo`, `garantir-la`, `fase-la`, `confírmano-la`, `esquecérmo-lo`, `tódo-los`, `Comezámo-lo`, `acadar-los`, `definímo-la`, `cosegui-lo`, `reprocesa-los`, `facer-lo`, `ábrelle-la`, `estudia-las`. Examples:
     - `terémo-la` (`teremos + a`, right next to split `ve-las → ver + as` in the same sentence) in [`gl_ctg-ud-dev.conllu` (`sent_id = dev-222`)](https://github.com/UniversalDependencies/UD_Galician-CTG/blob/91d3bc6e26e938873f597401f2c43a7913acc3b2/gl_ctg-ud-dev.conllu#L8973-L9036)
     - `mostrámo-lo` (`mostramos + o`, mistagged `NOUN` as `amod` of `número`) in [`gl_ctg-ud-dev.conllu` (`sent_id = dev-332`)](https://github.com/UniversalDependencies/UD_Galician-CTG/blob/91d3bc6e26e938873f597401f2c43a7913acc3b2/gl_ctg-ud-dev.conllu#L13684-L13740)
     - `garantir-la` (`garantir + a`, mistagged `NOUN`, right after split `promove-las`) in [`gl_ctg-ud-dev.conllu` (`sent_id = dev-351`)](https://github.com/UniversalDependencies/UD_Galician-CTG/blob/91d3bc6e26e938873f597401f2c43a7913acc3b2/gl_ctg-ud-dev.conllu#L14522-L14563)

Thanks a lot for maintaining the treebank!
```

---

### Spanish (`es`)

#### 3. `UD_Spanish-AnCora` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Spanish-AnCora/issues/new)

**Suggested title:** `Tokenization: MWT wrapping quotation marks ('matarte')`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed one isolated MWT wrapping quotation marks (`PUNCT`) in `UD_Spanish-AnCora`:

- `'matarte'` is encoded as a 4-token MWT (`'[PUNCT] + matar[VERB] + te[PRON] + '[PUNCT]`):
  - [`es_ancora-ud-train.conllu` (`sent_id = CESS-CAST-A-20000316-13150-s2A`)](https://github.com/UniversalDependencies/UD_Spanish-AnCora/blob/3ea1f747220979d91787a6d04b85734a42bf22a4/es_ancora-ud-train.conllu#L122757-L122808)

The surrounding single quotes should be tokenized as standalone `PUNCT` tokens (`SpaceAfter=No`) outside the `matarte → matar + te` MWT.

Thanks a lot for maintaining the treebank!
```

---

### Portuguese (`pt`)

#### 4. `UD_Portuguese-PetroGold` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/issues/new)

**Suggested title:** `Tokenization & MWTs: false/corrupt MWTs, unsplit e/ou, SCONJ+DET, and d'água`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed several tokenization and MWT issues in `UD_Portuguese-PetroGold`:

1. **False MWTs from automatic over-splitting on `d-`/`n-` (9 occurrences):**
   - Non-contracted words erroneously split into `ADP + NOUN`, e.g., `delta → de + elta`, `nula → em + ula`, `nulo → em + ulo`, `densa → de + ensa`, `diques → de + iques`:
     - `delta → de + elta` in [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-125`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L5418-L5451)
     - `nula → em + ula` in [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-338`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L9572-L9596)

2. **Corrupt MWT expansions (2 occurrences):**
   - `Potiguar-Ceará → Potiguar[PROPN] + lhe[PRON]` in [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-346`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L12725-L12810)
   - `líquido-gás → laquido[ADJ] + ís[NOUN]` in [`pt_petrogold-ud-train.conllu` (`sent_id = 241-20140227-MONOGRAFIA_0-33`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L10755-L10803)

3. **Unsplit slash conjunction `e/ou` (34 occurrences):**
   - Tokenized as a single `CCONJ` token instead of `e` + `/` + `ou`, e.g.:
     - [`pt_petrogold-ud-dev.conllu` (`sent_id = 240-20140220-MONOGRAFIA_0-5`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L13020-L13076)

4. **`ADP+DET` contractions tagged `SCONJ+DET` (6 occurrences):**
   - Prepositions `de` inside `dos`/`da` governing noun phrases are tagged `SCONJ` instead of `ADP`, e.g.:
     - `dos → de[SCONJ] + os[DET]` in [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-259`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L10005-L10092)
     - `da → de[SCONJ] + a[DET]` in [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-343`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L12582-L12636)

5. **Cross-Portuguese harmonization note on `d’água` (24 unsplit occurrences):**
   - `d’água` is kept unsplit here (e.g., [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-15`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L847-L958)), whereas `UD_Portuguese-GSD` splits it (`d' + água`) and `DANTEStocks`/`PPrincipe` use an MWT (`de + água`).

Thanks a lot for maintaining the treebank!
```

---

#### 5. `UD_Portuguese-CINTIL` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-CINTIL/issues/new)

**Suggested title:** `MWT harmonization: trailing underscore on ADP subtokens (de_), residual hyphen on enclitics (-se), and noutros ADP+ADJ`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed three systematic MWT representation divergences in `UD_Portuguese-CINTIL` compared to the other 9 Portuguese UD treebanks:

1. **Spurious trailing underscore on `ADP` MWT subtokens (32,116 occurrences):**
   - `do → de_ + o`, `da → de_ + a`, `no → em_ + o`, whereas the other 9 Portuguese treebanks use clean canonical forms (`de + o`, `em + o`). Examples:
     - [`pt_cintil-ud-dev.conllu` (`sent_id = 30721`)](https://github.com/UniversalDependencies/UD_Portuguese-CINTIL/blob/d586aabf1099dea777462d1c9c2d43ac9a352fa9/pt_cintil-ud-dev.conllu#L1-L16)
     - [`pt_cintil-ud-dev.conllu` (`sent_id = 30725`)](https://github.com/UniversalDependencies/UD_Portuguese-CINTIL/blob/d586aabf1099dea777462d1c9c2d43ac9a352fa9/pt_cintil-ud-dev.conllu#L45-L67)

2. **Residual leading hyphen on enclitic subtokens and lemmas inside MWTs (1,752 occurrences):**
   - `faz-se → faz + -se` (with `LEMMA = -se`), whereas the other 9 Portuguese treebanks strip the hyphen (`pode-se → pode + se`, `LEMMA = se`). Examples:
     - [`pt_cintil-ud-dev.conllu` (`sent_id = 30731`)](https://github.com/UniversalDependencies/UD_Portuguese-CINTIL/blob/d586aabf1099dea777462d1c9c2d43ac9a352fa9/pt_cintil-ud-dev.conllu#L122-L144)
     - [`pt_cintil-ud-dev.conllu` (`sent_id = 30740`)](https://github.com/UniversalDependencies/UD_Portuguese-CINTIL/blob/d586aabf1099dea777462d1c9c2d43ac9a352fa9/pt_cintil-ud-dev.conllu#L266-L288)

3. **`noutros` / `noutras` tagged `ADP+ADJ` (41 occurrences):**
   - Other Portuguese treebanks (`GSD`, `Bosque`, `Alienista`, `PortJur`) tag `outro(s)` inside these MWTs as `DET` or `PRON` rather than `ADJ`. Examples:
     - `noutras → em_ + outras[ADJ]` in [`pt_cintil-ud-dev.conllu` (`sent_id = 32442`)](https://github.com/UniversalDependencies/UD_Portuguese-CINTIL/blob/d586aabf1099dea777462d1c9c2d43ac9a352fa9/pt_cintil-ud-dev.conllu#L26149-L26155)
     - `noutros → em_ + outros[ADJ]` in [`pt_cintil-ud-dev.conllu` (`sent_id = 32481`)](https://github.com/UniversalDependencies/UD_Portuguese-CINTIL/blob/d586aabf1099dea777462d1c9c2d43ac9a352fa9/pt_cintil-ud-dev.conllu#L26854-L26862)

Thanks a lot for maintaining the treebank!
```

---

#### 6. `UD_Portuguese-GSD` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-GSD/issues/new)

**Suggested title:** `MWT UPOS & tokenization inconsistencies: VERB+PART (se), ADP+NUM (dum/num), SCONJ+DET, and d'água`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed several MWT UPOS and tokenization inconsistencies in `UD_Portuguese-GSD`:

1. **Enclitic `se` tagged `PART` (`VERB+PART`) instead of `PRON` (125 occurrences):**
   - Examples:
     - `Concentre-se → Concentre[VERB] + se[PART]` in [`pt_gsd-ud-dev.conllu` (`sent_id = dev-s31`)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-dev.conllu#L863-L887)
     - `desenvolve-se → desenvolve[VERB] + se[PART]` in [`pt_gsd-ud-dev.conllu` (`sent_id = dev-s226`)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-dev.conllu#L7273-L7301)

2. **Indefinite `dum`/`duma`/`num`/`numa` tagged `ADP+NUM` instead of `ADP+DET` (45 occurrences):**
   - Examples:
     - `dum → de[ADP] + um[NUM]` in [`pt_gsd-ud-dev.conllu` (`sent_id = dev-s28`)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-dev.conllu#L738-L766)
     - `dum → de[ADP] + um[NUM]` in [`pt_gsd-ud-dev.conllu` (`sent_id = dev-s291`)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-dev.conllu#L9149-L9192)

3. **`ADP+DET` contractions tagged `SCONJ+DET` (22 occurrences):**
   - Examples:
     - `no → em[SCONJ] + o[DET]` in [`pt_gsd-ud-dev.conllu` (`sent_id = dev-s246`)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-dev.conllu#L7853-L7870)
     - `do → de[SCONJ] + o[DET]` in [`pt_gsd-ud-dev.conllu` (`sent_id = dev-s647`)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-dev.conllu#L21113-L21173)

4. **Cross-Portuguese harmonization note on `d'água` (4 occurrences split as `d' + água` without MWT):**
   - Examples: [`pt_gsd-ud-train.conllu` (`sent_id = train-s885`)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L27837-L27892), [`sent_id = train-s4913`](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L154424-L154478) (whereas `PetroGold`/`Bosque`/`PortJur` keep it unsplit and `DANTEStocks`/`PPrincipe` use MWT `de + água`).

Thanks a lot for maintaining the treebank!
```

---

#### 7. `UD_Portuguese-Bosque` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/issues/new)

**Suggested title:** `Tokenization & MWTs: SCONJ+DET (93 cases), ADP+NUM (dum/num), unsplit e/ou, and d'Água`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed a few tokenization and MWT UPOS issues in `UD_Portuguese-Bosque`:

1. **`ADP+DET` contractions tagged `SCONJ+DET` (93 occurrences):**
   - Preposition `de` inside `do`/`das` (e.g., in comparative `do que` or before NPs) is tagged `SCONJ` instead of `ADP`. Examples:
     - `do → de[SCONJ] + o[DET]` in [`pt_bosque-ud-dev.conllu` (`sent_id = CF889-5`)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L1417-L1452)
     - `das → de[SCONJ] + as[DET]` in [`pt_bosque-ud-dev.conllu` (`sent_id = CP880-4`)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L12855-L12902)

2. **Indefinite `num` tagged `ADP+NUM` instead of `ADP+DET` (7 occurrences):**
   - Examples:
     - `Num → Em[ADP] + um[NUM]` in [`pt_bosque-ud-dev.conllu` (`sent_id = CP937-5`)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L23568-L23639)
     - `num → em[ADP] + um[NUM]` in [`pt_bosque-ud-dev.conllu` (`sent_id = CP1003-3`)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L35081-L35128)

3. **Unsplit slash conjunction `e/ou` (3 occurrences):**
   - Tokenized as a single `CCONJ` token instead of `e` + `/` + `ou`:
     - [`pt_bosque-ud-train.conllu` (`sent_id = CF207-4`)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L22430-L22499)
     - [`pt_bosque-ud-train.conllu` (`sent_id = CF361-2`)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L38677-L38707)

4. **Cross-Portuguese note on `d'Água` (1 unsplit occurrence):**
   - [`pt_bosque-ud-train.conllu` (`sent_id = CP198-4`)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L117516-L117546) (compared to `d' + água` in `GSD` and MWT `de + água` in `DANTEStocks`/`PPrincipe`).

Thanks a lot for maintaining the treebank!
```

---

#### 8. `UD_Portuguese-PortJur` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/issues/new)

**Suggested title:** `Tokenization: unsplit e/ou (9 cases) and D'Água`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed two tokenization items in `UD_Portuguese-PortJur`:

1. **Unsplit slash conjunction `e/ou` (9 occurrences):**
   - Tokenized as a single `CCONJ` token instead of `e` + `/` + `ou`. Examples:
     - [`pt_portjur-ud-dev.conllu` (`sent_id = JURSTJ_DOC007_SENT0001`)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-dev.conllu#L796-L880)
     - [`pt_portjur-ud-test.conllu` (`sent_id = JURLHB_DOC001_SENT0035`)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-test.conllu#L18829-L19135)

2. **Cross-Portuguese note on `D'Água` (1 unsplit occurrence):**
   - [`pt_portjur-ud-train.conllu` (`sent_id = JURSTJ_DOC007_SENT0030`)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-train.conllu#L41977-L42055) (split as `d' + água` in `GSD` and as MWT `de + água` in `DANTEStocks`/`PPrincipe`).

Thanks a lot for maintaining the treebank!
```

---

#### 9. `UD_Portuguese-DANTEStocks` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks/issues/new)

**Suggested title:** `Tokenization & MWTs: slash form c/ (134 cases), ADP+NUM (num), and d'água`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed the following tokenization/MWT items in `UD_Portuguese-DANTEStocks`:

1. **Slash form `c/` (`ADP`, 134 occurrences; plus `s/`, 4 occurrences):**
   - Kept as a single token containing a slash (`c/`). Examples:
     - [`pt_dantestocks-ud-dev.conllu` (`sent_id = dante_01_468803201006055424l`)](https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks/blob/a3646810b30b5005cca8323b53ca7dc7bdde1287/pt_dantestocks-ud-dev.conllu#L767-L790)
     - [`pt_dantestocks-ud-dev.conllu` (`sent_id = dante_01_461152970496040960l`)](https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks/blob/a3646810b30b5005cca8323b53ca7dc7bdde1287/pt_dantestocks-ud-dev.conllu#L1664-L1681)

2. **Indefinite `num` tagged `ADP+NUM` instead of `ADP+DET` (2 occurrences):**
   - Example: [`pt_dantestocks-ud-train.conllu` (`sent_id = dante_01_456870343760551936l`)](https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks/blob/a3646810b30b5005cca8323b53ca7dc7bdde1287/pt_dantestocks-ud-train.conllu#L11872-L11890)

3. **Cross-Portuguese note on `d'água` (1 MWT occurrence `d'água → de + água`):**
   - [`pt_dantestocks-ud-dev.conllu` (`sent_id = dante_01_446614183992627200l`)](https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks/blob/a3646810b30b5005cca8323b53ca7dc7bdde1287/pt_dantestocks-ud-dev.conllu#L10467-L10484) (kept unsplit in `PetroGold`/`Bosque`/`PortJur` and split as `d' + água` in `GSD`).

Thanks a lot for maintaining the treebank!
```

---

#### 10. `UD_Portuguese-PPrincipe` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe/issues/new)

**Suggested title:** `MWTs: indefinite num tagged ADP+NUM (5 cases) and d'água harmonization`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed two MWT items in `UD_Portuguese-PPrincipe`:

1. **Indefinite `num` tagged `ADP+NUM` instead of `ADP+DET` (5 occurrences):**
   - Example: `num → em[ADP] + um[NUM]` in [`pt_pprincipe-ud-test.conllu` (`sent_id = PPRINCE_S0280_0280a`)](https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe/blob/388ee9ff1880a662d247a7876f12421c80deb0eb/pt_pprincipe-ud-test.conllu#L4365-L4383)

2. **Cross-Portuguese note on `d'água` (1 MWT occurrence `d'água → de + água`):**
   - [`pt_pprincipe-ud-test.conllu` (`sent_id = PPRINCE_S1310_1310a`)](https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe/blob/388ee9ff1880a662d247a7876f12421c80deb0eb/pt_pprincipe-ud-test.conllu#L18764-L18793) (kept unsplit in `PetroGold`/`Bosque`/`PortJur` and split as `d' + água` in `GSD`).

Thanks a lot for maintaining the treebank!
```

---

#### 11. `UD_Portuguese-Porttinari` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-Porttinari/issues/new)

**Suggested title:** `MWT UPOS: indefinite num/numa tagged ADP+NUM instead of ADP+DET (3 cases)`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed 3 occurrences in `UD_Portuguese-Porttinari` where indefinite `num`/`numa` are tagged `ADP+NUM` instead of `ADP+DET`:

- Example: `num → em[ADP] + um[NUM]` in [`pt_porttinari-ud-dev.conllu` (`sent_id = FOLHA_DOC000025_SENT018`)](https://github.com/UniversalDependencies/UD_Portuguese-Porttinari/blob/36e089fdf03ee8c2b4b6f643347b675b5d0f9d3f/pt_porttinari-ud-dev.conllu#L14609-L14647)

Thanks a lot for maintaining the treebank!
```

---

### Old Occitan (`pro`)

#### 12. `UD_Old_Occitan-CorAG` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG/issues/new)

**Suggested title:** `MWT representation: synthetic hyphens injected in unhyphenated MWTs (1,597 cases)`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed that `UD_Old_Occitan-CorAG` inserts synthetic hyphens on both subtokens in **1,597 MWTs** where no hyphen is present in the surface form (e.g., `del → de- + -lo`, `deu → de- + -lo`, `au → a- + -lo`), diverging from `UD_Old_Occitan-CronOc` (`del → de + lo`) and all other Romance UD treebanks.

Examples:
- [`pro_corag-ud-dev.conllu` (`sent_id = 1214-1342_Deux_1_1_7_103_1`)](https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG/blob/637d223a136b8eaefcebc41b01b1e368176ba63e/pro_corag-ud-dev.conllu#L1-L67)
- [`pro_corag-ud-dev.conllu` (`sent_id = 1214-1342_Deux_1_1_7_105_1`)](https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG/blob/637d223a136b8eaefcebc41b01b1e368176ba63e/pro_corag-ud-dev.conllu#L125-L150)

Removing these synthetic hyphens from MWT subtoken `FORM`s would align `CorAG` with `CronOc` and pan-Romance UD guidelines.

Thanks a lot for maintaining the treebank!
```

---

#### 13. `UD_Old_Occitan-CronOc` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc/issues/new)

**Suggested title:** `Tokenization / MISC: missing SpaceAfter=No on elided proclitics (l', d', qu')`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed **746 occurrences** in `UD_Old_Occitan-CronOc` where trailing-apostrophe elided proclitics (`l'`, `d'`, `qu'`) are missing `SpaceAfter=No` in `MISC`, causing a bogus space on text reconstruction (`l' autre`).

Examples:
- `l'` in [`pro_cronoc-ud-dev.conllu` (`sent_id = 13th_Lagrasse_1231`)](https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc/blob/ba1dbb274bf12c18b17495e801a9bf3b18d301bf/pro_cronoc-ud-dev.conllu#L38-L58)
- `d'` in [`pro_cronoc-ud-dev.conllu` (`sent_id = 13th_Lagrasse_1233`)](https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc/blob/ba1dbb274bf12c18b17495e801a9bf3b18d301bf/pro_cronoc-ud-dev.conllu#L78-L136)

Thanks a lot for maintaining the treebank!
```

---

### Italian (`it`) & Sardinian (`sc`)

#### 14. `UD_Italian-Old` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Italian-Old/issues/new)

**Suggested title:** `MWT issues: standalone apostrophe subtoken (7), plural a'/de' expanded to il (154), inverted nei, and sen PRON/ADV`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed four MWT issues in `UD_Italian-Old`:

1. **Standalone apostrophe `'` emitted as a `DET` subtoken inside MWTs (7 occurrences):**
   - `de' → de[ADP] + '[DET]` in [`it_old-ud-test.conllu` (`sent_id = OldItalian_Dante_Inferno-1119`)](https://github.com/UniversalDependencies/UD_Italian-Old/blob/59a78f5ad6792014c48741d8bc4664ff3d5263da/it_old-ud-test.conllu#L359-L418) and [`sent_id = OldItalian_Dante_Inferno-1148`](https://github.com/UniversalDependencies/UD_Italian-Old/blob/59a78f5ad6792014c48741d8bc4664ff3d5263da/it_old-ud-test.conllu#L1457-L1481)
   - `a' → a[ADP] + '[DET]` in [`it_old-ud-train.conllu` (`sent_id = OldItalian_Dante_Inferno-807`)](https://github.com/UniversalDependencies/UD_Italian-Old/blob/59a78f5ad6792014c48741d8bc4664ff3d5263da/it_old-ud-train.conllu#L28715-L28745)

2. **Plural apocopated contractions (`a'`, `de'`, `ne'`, `co'`, `da'`) expanded to singular `FORM = il` with `Number=Plur` (154 occurrences vs. 24 using `i`):**
   - Examples:
     - `de' → di + il[Number=Plur]` in [`it_old-ud-dev.conllu` (`sent_id = OldItalian_Dante_Inferno-1047`)](https://github.com/UniversalDependencies/UD_Italian-Old/blob/59a78f5ad6792014c48741d8bc4664ff3d5263da/it_old-ud-dev.conllu#L2017-L2095)
     - `a' → a + il[Number=Plur]` in [`it_old-ud-dev.conllu` (`sent_id = OldItalian_Dante_Inferno-1065`)](https://github.com/UniversalDependencies/UD_Italian-Old/blob/59a78f5ad6792014c48741d8bc4664ff3d5263da/it_old-ud-dev.conllu#L2781-L2814)

3. **Inverted MWT subtokens (1 occurrence):**
   - `12-13 nei` expands to `12 il[DET] + 13 in[ADP]` in [`it_old-ud-train.conllu` (`sent_id = OldItalian_Dante_Purgatorio-870`)](https://github.com/UniversalDependencies/UD_Italian-Old/blob/59a78f5ad6792014c48741d8bc4664ff3d5263da/it_old-ud-train.conllu#L70029-L70089)

4. **Internal UPOS oscillation on `sen → se + ne` (`PRON+PRON` 26 vs. `PRON+ADV` 19):**
   - Examples of `ne[ADV]`: [`it_old-ud-dev.conllu` (`sent_id = OldItalian_Dante_Inferno-1009`)](https://github.com/UniversalDependencies/UD_Italian-Old/blob/59a78f5ad6792014c48741d8bc4664ff3d5263da/it_old-ud-dev.conllu#L240-L273), [`sent_id = OldItalian_Dante_Inferno-1022`](https://github.com/UniversalDependencies/UD_Italian-Old/blob/59a78f5ad6792014c48741d8bc4664ff3d5263da/it_old-ud-dev.conllu#L728-L786)

Thanks a lot for maintaining the treebank!
```

---

#### 15. `UD_Italian-ISDT` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Italian-ISDT/issues/new)

**Suggested title:** `MWT UPOS: enclitic vi tagged ADV (VERB+ADV) in 15 cases`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed **15 MWTs** in `UD_Italian-ISDT` where the enclitic locative/pronominal clitic `vi` is tagged `ADV` (`VERB+ADV`) instead of `PRON` (`VERB+PRON`), inconsistent with other clitic `vi` annotations.

Examples:
- `innestarvi → innestar[VERB] + vi[ADV]` in [`it_isdt-ud-test.conllu` (`sent_id = tut-206`)](https://github.com/UniversalDependencies/UD_Italian-ISDT/blob/155bd688b87b02a0df4dfc36908546a3cf274688/it_isdt-ud-test.conllu#L3697-L3759)
- `farvi → far[VERB] + vi[ADV]` in [`it_isdt-ud-test.conllu` (`sent_id = tut-558`)](https://github.com/UniversalDependencies/UD_Italian-ISDT/blob/155bd688b87b02a0df4dfc36908546a3cf274688/it_isdt-ud-test.conllu#L4053-L4106)

Thanks a lot for maintaining the treebank!
```

---

#### 16. `UD_Italian-KIParlaForest` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Italian-KIParlaForest/issues/new)

**Suggested title:** `Corrupt MWT span: 12-13 dal -> il + traffico`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed one misaligned MWT span in `UD_Italian-KIParlaForest`:

- `12-13 dal` expands to `12 il[DET]` + `13 traffico[NOUN]` (missing the `da[ADP]` subtoken and covering the following noun):
  - [`it_kiparlaforest-ud-train.conllu` (`sent_id = PBB004_605_606`)](https://github.com/UniversalDependencies/UD_Italian-KIParlaForest/blob/d11ff16390868b32312bb43fde733abdc86a8cab/it_kiparlaforest-ud-train.conllu#L5524-L5550)

Thanks a lot for maintaining the treebank!
```

---

#### 17. `UD_Italian-MarkIT` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Italian-MarkIT/issues/new)

**Suggested title:** `Tokenization / MISC: missing SpaceAfter=No on elided proclitics (l', d', un')`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed **940 occurrences** in `UD_Italian-MarkIT` where trailing-apostrophe proclitics (`l'`, `d'`, `un'`) omit `SpaceAfter=No` in `MISC`, causing a bogus space on text reconstruction (`l' Italia`).

Examples:
- [`it_markit-ud-dev.conllu` (`sent_id = 322`)](https://github.com/UniversalDependencies/UD_Italian-MarkIT/blob/40d333004758b8e390dd5eb02e95e964c2f500c7/it_markit-ud-dev.conllu#L2-L39)
- [`it_markit-ud-dev.conllu` (`sent_id = 341`)](https://github.com/UniversalDependencies/UD_Italian-MarkIT/blob/40d333004758b8e390dd5eb02e95e964c2f500c7/it_markit-ud-dev.conllu#L111-L159)

Thanks a lot for maintaining the treebank!
```

---

#### 18. `UD_Sardinian-ContSar` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Sardinian-ContSar/issues/new)

**Suggested title:** `MWT UPOS: enclitic nci tagged ADV (intrendinci -> intrendi + nci)`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed one MWT in `UD_Sardinian-ContSar` where the enclitic clitic `nci` is tagged `ADV` (`VERB+ADV`) while all other verb+clitic MWTs use `PRON`:

- `intrendinci → intrendi[VERB] + nci[ADV]` in [`sc_contsar-ud-test.conllu` (`sent_id = NEW-casteddu-wiki-14`)](https://github.com/UniversalDependencies/UD_Sardinian-ContSar/blob/b26c42e29aa452947cf76611a17c13ba22ed36eb/sc_contsar-ud-test.conllu#L1089-L1139)

Thanks a lot for maintaining the treebank!
```

---

### French / Old & Middle French (`fr`, `fro`, `frm`)

#### 19. `UD_French-ALTS` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_French-ALTS/issues/new)

**Suggested title:** `Tokenization / MISC: missing SpaceAfter=No on elided proclitics (l', d', qu')`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed **779 occurrences** in `UD_French-ALTS` where trailing-apostrophe proclitics (`l'`, `d'`, `qu'`) omit `SpaceAfter=No` in `MISC`.

Examples:
- [`fr_alts-ud-dev.conllu` (`sent_id = 1578_Terrien_1_22_1_2_1`)](https://github.com/UniversalDependencies/UD_French-ALTS/blob/9b690dcc8fa4a600f01cd924e84af63c71ca3e1d/fr_alts-ud-dev.conllu#L4868-L4921)
- [`fr_alts-ud-dev.conllu` (`sent_id = 1578_Terrien_1_22_1_2_2`)](https://github.com/UniversalDependencies/UD_French-ALTS/blob/9b690dcc8fa4a600f01cd924e84af63c71ca3e1d/fr_alts-ud-dev.conllu#L4923-L4957)

Thanks a lot for maintaining the treebank!
```

---

#### 20. `UD_Old_French-ALTM` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Old_French-ALTM/issues/new)

**Suggested title:** `Tokenization / MISC: missing SpaceAfter=No on elided proclitics (l', d', qu')`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed **424 occurrences** in `UD_Old_French-ALTM` where trailing-apostrophe proclitics (`l'`, `d'`, `qu'`) omit `SpaceAfter=No` in `MISC`.

Example:
- [`fro_altm-ud-test.conllu` (`sent_id = 1314_Atir_1_1_1_1_1`)](https://github.com/UniversalDependencies/UD_Old_French-ALTM/blob/4edc7cfc96e1da3cfad21a819952f9506b5acf87/fro_altm-ud-test.conllu#L1-L77)

Thanks a lot for maintaining the treebank!
```

---

#### 21. `UD_Middle_French-ALTM` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Middle_French-ALTM/issues/new)

**Suggested title:** `Tokenization / MISC: missing SpaceAfter=No on elided proclitics (l', d', qu')`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed **180 occurrences** in `UD_Middle_French-ALTM` where trailing-apostrophe proclitics (`l'`, `d'`, `qu'`) omit `SpaceAfter=No` in `MISC`.

Example:
- [`frm_altm-ud-test.conllu` (`sent_id = 1425_Style_1_1_1_1_1`)](https://github.com/UniversalDependencies/UD_Middle_French-ALTM/blob/81d9b2490cc601133d706463cc3c74aecc3d21bd/frm_altm-ud-test.conllu#L1-L111)

Thanks a lot for maintaining the treebank!
```

---

### Romanian (`ro`)

#### 22. `UD_Romanian-Nonstandard` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Romanian-Nonstandard/issues/new)

**Suggested title:** `Tokenization: inconsistent hyphen attachment on s-au (s- + au vs. s + -au)`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed an internal inconsistency in `UD_Romanian-Nonstandard` regarding hyphen attachment on the same clitic+auxiliary sequence:

- `s- + au` occurs **1,082 times**, while `s + -au` occurs **707 times** (1,564 `-au` tokens in total).
- Examples of `-au` (`AUX`):
  - [`ro_nonstandard-ud-dev.conllu` (`sent_id = dev-1405`)](https://github.com/UniversalDependencies/UD_Romanian-Nonstandard/blob/b13eb26b15aae059df22cc705bdac66bc1337009/ro_nonstandard-ud-dev.conllu#L10249-L10265)
  - [`ro_nonstandard-ud-dev.conllu` (`sent_id = dev-1605`)](https://github.com/UniversalDependencies/UD_Romanian-Nonstandard/blob/b13eb26b15aae059df22cc705bdac66bc1337009/ro_nonstandard-ud-dev.conllu#L14450-L14507)

Standardizing hyphen attachment to the reduced clitic (`s- + au`) would make tokenization consistent across the corpus.

Thanks a lot for maintaining the treebank!
```

---

### Official UD Documentation (`UniversalDependencies/docs`)

#### 23. `UniversalDependencies/docs` — [Open new issue ↗](https://github.com/UniversalDependencies/docs/issues/new)

**Suggested title:** `Romance tokenization docs out of sync with UD v2.19 treebanks (gl, it, fro, ro, pt)`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across all 51 Romance UD v2.19 treebanks, we noticed five language-specific documentation pages that contradict current UD v2.19 treebank data:

1. **Galician — [`_gl/tokenization.md`](https://github.com/UniversalDependencies/docs/blob/pages-source/_gl/tokenization.md):**
   - States *"The Galician UD treebank does not contain multiword tokens"*, contradicting [`_gl/index.md`](https://github.com/UniversalDependencies/docs/blob/pages-source/_gl/index.md) and **16,766 MWTs** across all 3 Galician treebanks.
2. **Italian — [`_it/tokenization.md`](https://github.com/UniversalDependencies/docs/blob/pages-source/_it/tokenization.md):**
   - States *"The Italian UD treebank does not contain multiword tokens"*, contradicting [`_it/index.md`](https://github.com/UniversalDependencies/docs/blob/pages-source/_it/index.md) and **59,841 MWTs** across all 11 Italian treebanks; also omits the conditional partitive `DET` rule already used in 10/11 modern Italian treebanks.
3. **Old French — [`_fro/index.md`](https://github.com/UniversalDependencies/docs/blob/pages-source/_fro/index.md):**
   - States that contractions are kept unsplit, whereas UD v2.19 has **2,794 MWTs** across both Old French treebanks.
4. **Romanian — [`_ro/index.md`](https://github.com/UniversalDependencies/docs/blob/pages-source/_ro/index.md):**
   - States that hyphens in clitic groups (`ne-am`, `v-ați`) are tokenized as separate `PUNCT` tokens, whereas in all 3 Romanian treebanks 0% of clitic hyphens are standalone (they are always attached to the reduced clitic/preposition, e.g., `s- + a`, `să + -i`).
5. **Portuguese — [`_pt/index.md`](https://github.com/UniversalDependencies/docs/blob/pages-source/_pt/index.md):**
   - Prescribes splitting hyphenated compounds via MWT without the hyphen (`homen-aranha → homen + aranha`), whereas all 10 Portuguese treebanks keep **5,600** lexical compounds as single tokens (vs. ~10 lexical MWTs in 1.68M words).

We would be happy to help prepare PRs to bring these pages up to date!
```
