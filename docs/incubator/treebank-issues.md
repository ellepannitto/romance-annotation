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
| 3 | [`UD_Spanish-AnCora`](https://github.com/UniversalDependencies/UD_Spanish-AnCora/issues) | External (Daniel Zeman) | `1.1` | MWT wrapping quotes (`'matarte'`) | 1 | `Fixed` | [#97 ↗](https://github.com/UniversalDependencies/UD_Spanish-AnCora/issues/97) |
| 4 | [`UD_Portuguese-PetroGold`](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/issues) | External (Elvis de Souza / Cláudia Freitas) | `1.1` | Unsplit `e/ou`; false MWTs (`delta`/`nula`); corrupt MWTs (`Potiguar-Ceará`/`líquido-gás`); `SCONJ+DET`; `d'água` unsplit | 34 + 7 + 2 + 6 + 24 | `To open` | — |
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

## External Issues to Open (Copyable GitHub Drafts)

*(Already-opened and fixed issues — **#1 `UD_Galician-TreeGal`**, **#2 `UD_Galician-CTG`**, **#3 `UD_Spanish-AnCora`** — have been removed from this list and remain tracked in the Summary Checklist above.)*

### Portuguese (`pt`)

#### 4. `UD_Portuguese-PetroGold` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/issues/new)

**Suggested title:** `Tokenization & MWTs: false/corrupt MWTs, unsplit e/ou (34), SCONJ+DET (6), and d'água (24)`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed several tokenization and MWT issues in `UD_Portuguese-PetroGold`:

1. **False MWTs from automatic over-splitting on `d-`/`n-` (7 occurrences):**
     - `delta -> de[ADP] + elta[NOUN]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-125`, L5420)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L5420)
     - `nula -> em[ADP] + ula[NOUN]` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-338`, L9582)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L9582)
     - `nula -> em[ADP] + ula[NOUN]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 24-20150122-MONOGRAFIA_0-587`, L56915)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L56915)
     - `nulo -> em[ADP] + ulo[NOUN]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 271-20150810-MONOGRAFIA_0-134`, L151314)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L151314)
     - `nulo -> em[ADP] + ulo[NOUN]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 271-20150810-MONOGRAFIA_0-137`, L151405)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L151405)
     - `densa -> de[ADP] + ensa[NOUN]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 271-20150810-MONOGRAFIA_0-406`, L158565)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L158565)
     - `diques -> de[ADP] + iques[NOUN]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 20-20140904-TESEDSC_0-201`, L191168)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L191168)

2. **Corrupt MWT expansions (2 occurrences):**
   - `Potiguar-Ceará → Potiguar[PROPN] + lhe[PRON]` in [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-346`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L12725-L12810)
   - `líquido-gás → laquido[ADJ] + ís[NOUN]` in [`pt_petrogold-ud-train.conllu` (`sent_id = 241-20140227-MONOGRAFIA_0-33`)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L10755-L10803)

3. **Unsplit slash conjunction `e/ou` (34 occurrences):**
   - Tokenized as a single `CCONJ` token instead of `e` + `/` + `ou`:
     - `e/ou` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 240-20140220-MONOGRAFIA_0-5`, L13047)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L13047)
     - `e/ou` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 240-20140220-MONOGRAFIA_0-219`, L19575)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L19575)
     - `e/ou` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 240-20140220-MONOGRAFIA_0-367`, L24003)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L24003)
     - `e/ou` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-25`, L883)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L883)
     - `e/ou` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-26`, L958)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L958)
     - `e/ou` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-44`, L1390)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L1390)
     - `e/ou` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-86`, L2383)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L2383)
     - `e/ou` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-406`, L11272)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L11272)
     - `e/ou` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-410`, L11396)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L11396)
     - `e/ou` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-478`, L13587)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L13587)
     - `e/ou` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-490`, L14012)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L14012)
     - `e/ou` — [`pt_petrogold-ud-test.conllu` (`sent_id = 119-20141209-TESEMSC_0-550`, L15925)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L15925)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 247-20140910-MONOGRAFIA_0-34`, L1164)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L1164)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 247-20140910-MONOGRAFIA_0-200`, L6545)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L6545)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 247-20140910-MONOGRAFIA_0-203`, L6642)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L6642)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 247-20140910-MONOGRAFIA_0-215`, L6963)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L6963)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 241-20140227-MONOGRAFIA_0-7`, L10182)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L10182)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 241-20140227-MONOGRAFIA_0-244`, L17187)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L17187)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 284-20150917-MONOGRAFIA_0-114`, L20960)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L20960)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 284-20150917-MONOGRAFIA_0-265`, L25368)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L25368)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 24-20150122-MONOGRAFIA_0-77`, L43077)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L43077)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 161-20150810-MONOGRAFIA_0-64`, L72135)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L72135)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 161-20150810-MONOGRAFIA_0-205`, L75850)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L75850)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-89`, L99331)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L99331)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-236`, L104473)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L104473)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-273`, L105839)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L105839)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-421`, L110998)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L110998)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-452`, L112123)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L112123)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-567`, L115515)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L115515)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 271-20150810-MONOGRAFIA_0-37`, L148004)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L148004)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 391-20160914-MONOGRAFIA_0-96`, L166390)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L166390)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 25-20150123-MONOGRAFIA_0-286`, L178576)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L178576)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 20-20140904-TESEDSC_0-372`, L197850)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L197850)
     - `e/ou` — [`pt_petrogold-ud-train.conllu` (`sent_id = 20-20140904-TESEDSC_0-1334`, L233706)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L233706)

4. **`ADP+DET` contractions tagged `SCONJ+DET` (6 occurrences):**
   - Preposition `de` inside `dos`/`da`/`do` governing noun phrases is tagged `SCONJ` instead of `ADP`:
     - `dos -> de[SCONJ] + os[DET]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-259`, L10033)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L10033)
     - `da -> de[SCONJ] + a[DET]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-343`, L12630)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L12630)
     - `da -> de[SCONJ] + a[DET]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 240-20140220-MONOGRAFIA_0-408`, L25327)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L25327)
     - `da -> de[SCONJ] + a[DET]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 398-20160721-MONOGRAFIA_0-353`, L39408)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L39408)
     - `das -> de[SCONJ] + as[DET]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 24-20150122-MONOGRAFIA_0-267`, L49081)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L49081)
     - `do -> de[SCONJ] + o[DET]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-324`, L107782)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L107782)

5. **Cross-Portuguese harmonization note on `d’água` (24 unsplit occurrences):**
   - Kept unsplit here, whereas `UD_Portuguese-GSD` splits it (`d' + água`) and `DANTEStocks`/`PPrincipe` use an MWT (`de + água`):
     - `d’água [unsplit PUNCT]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-15`, L932)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L932)
     - `d’água [unsplit NOUN]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-83`, L3856)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L3856)
     - `d'águas [unsplit ADJ]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-103`, L4691)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L4691)
     - `d'Água [unsplit PROPN]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-143`, L6199)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L6199)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-155`, L6660)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L6660)
     - `d'Água [unsplit PROPN]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-218`, L8498)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L8498)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-227`, L8928)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L8928)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-331`, L12307)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L12307)
     - `d'água [unsplit ADJ]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-335`, L12436)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L12436)
     - `d'água [unsplit ADJ]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-335`, L12449)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L12449)
     - `d'água [unsplit ADJ]` — [`pt_petrogold-ud-dev.conllu` (`sent_id = 411-20150702-MONOGRAFIA_0-335`, L12459)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-dev.conllu#L12459)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-test.conllu` (`sent_id = 243-20141015-MONOGRAFIA_1-6`, L25980)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-test.conllu#L25980)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 247-20140910-MONOGRAFIA_0-51`, L1557)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L1557)
     - `d’água [unsplit NOUN]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 247-20140910-MONOGRAFIA_0-53`, L1673)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L1673)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 247-20140910-MONOGRAFIA_0-166`, L5566)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L5566)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 283-20150917-MONOGRAFIA_0-438`, L68901)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L68901)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 161-20150810-MONOGRAFIA_0-68`, L72204)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L72204)
     - `d’águas [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 161-20150810-MONOGRAFIA_0-451`, L82669)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L82669)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-3`, L96089)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L96089)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-74`, L98834)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L98834)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-177`, L102537)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L102537)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-320`, L107658)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L107658)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 334-20150521-MONOGRAFIA_0-370`, L109378)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L109378)
     - `d’água [unsplit ADJ]` — [`pt_petrogold-ud-train.conllu` (`sent_id = 20-20140904-TESEDSC_0-1155`, L226851)](https://github.com/UniversalDependencies/UD_Portuguese-PetroGold/blob/a26c97c05033c6164e337280671411485a1d65a5/pt_petrogold-ud-train.conllu#L226851)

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

**Suggested title:** `MWT UPOS & tokenization inconsistencies: VERB+PART (se), ADP+NUM (dum/num), SCONJ+DET (22), and d'água (4)`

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
     - `no -> em[SCONJ] + o[DET]` — [`pt_gsd-ud-dev.conllu` (`sent_id = dev-s246`, L7858)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-dev.conllu#L7858)
     - `do -> de[SCONJ] + o[DET]` — [`pt_gsd-ud-dev.conllu` (`sent_id = dev-s647`, L21124)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-dev.conllu#L21124)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-dev.conllu` (`sent_id = dev-s1094`, L34860)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-dev.conllu#L34860)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-test.conllu` (`sent_id = test-s709`, L22326)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-test.conllu#L22326)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-test.conllu` (`sent_id = test-s983`, L30902)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-test.conllu#L30902)
     - `do -> de[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s8`, L318)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L318)
     - `dos -> de[SCONJ] + os[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s1579`, L49478)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L49478)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s1910`, L59743)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L59743)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s1933`, L60548)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L60548)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s2191`, L68381)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L68381)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s2471`, L77177)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L77177)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s2538`, L79242)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L79242)
     - `do -> de[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s2886`, L90562)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L90562)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s3001`, L94187)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L94187)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s3310`, L103931)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L103931)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s3376`, L105783)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L105783)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s4977`, L156573)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L156573)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s6607`, L209116)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L209116)
     - `do -> de[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s7166`, L226928)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L226928)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s7370`, L233184)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L233184)
     - `do -> de[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s8182`, L258272)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L258272)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s9258`, L293068)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L293068)

4. **Cross-Portuguese harmonization note on `d'água` (4 occurrences split as `d' + água` without MWT):**
   - Whereas `PetroGold`/`Bosque`/`PortJur` keep it unsplit and `DANTEStocks`/`PPrincipe` use MWT `de + água`:
     - `d' + água [split]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s885`, L27888)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L27888)
     - `d' + água [split]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s4913`, L154472)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L154472)
     - `d' + água [split]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s6275`, L198593)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L198593)
     - `d' + água [split]` — [`pt_gsd-ud-train.conllu` (`sent_id = train-s7261`, L229908)](https://github.com/UniversalDependencies/UD_Portuguese-GSD/blob/58dccb570416fa13a52b6f6b398b17bea872907c/pt_gsd-ud-train.conllu#L229908)

Thanks a lot for maintaining the treebank!
```

---

#### 7. `UD_Portuguese-Bosque` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/issues/new)

**Suggested title:** `Tokenization & MWTs: SCONJ+DET (93 cases), ADP+NUM (dum/num), unsplit e/ou (3), and d'Água`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed a few tokenization and MWT UPOS issues in `UD_Portuguese-Bosque`:

1. **`ADP+DET` contractions tagged `SCONJ+DET` (93 occurrences):**
   - Preposition `de` inside `do`/`das`/`da`/`dos` (e.g., in comparative `do que` or before NPs) is tagged `SCONJ` instead of `ADP`:
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-dev.conllu` (`sent_id = CF889-5`, L1444)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L1444)
     - `das -> de[SCONJ] + as[DET]` — [`pt_bosque-ud-dev.conllu` (`sent_id = CP880-4`, L12873)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L12873)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-dev.conllu` (`sent_id = CP924-5`, L21473)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L21473)
     - `da -> de[SCONJ] + a[DET]` — [`pt_bosque-ud-dev.conllu` (`sent_id = CP929-7`, L22373)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L22373)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-dev.conllu` (`sent_id = CP959-3`, L27793)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L27793)
     - `dos -> de[SCONJ] + os[DET]` — [`pt_bosque-ud-dev.conllu` (`sent_id = CP979-1`, L31206)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L31206)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-dev.conllu` (`sent_id = CP981-3`, L31582)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L31582)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-test.conllu` (`sent_id = CF795-2`, L4077)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-test.conllu#L4077)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-test.conllu` (`sent_id = CF795-3`, L4116)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-test.conllu#L4116)
     - `Ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-test.conllu` (`sent_id = CF828-5`, L7585)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-test.conllu#L7585)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-test.conllu` (`sent_id = CP804-2`, L22311)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-test.conllu#L22311)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-test.conllu` (`sent_id = CP828-4`, L26622)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-test.conllu#L26622)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-test.conllu` (`sent_id = CP832-2`, L27419)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-test.conllu#L27419)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-test.conllu` (`sent_id = CP839-4`, L28848)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-test.conllu#L28848)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-test.conllu` (`sent_id = CP869-4`, L32894)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-test.conllu#L32894)
     - `da -> de[SCONJ] + a[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF27-2`, L2523)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L2523)
     - `no -> em[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF27-2`, L2586)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L2586)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF219-3`, L23907)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L23907)
     - `dos -> de[SCONJ] + os[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF297-1`, L31990)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L31990)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF363-1`, L38909)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L38909)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF450-4`, L48463)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L48463)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF560-2`, L60363)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L60363)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF591-10`, L64118)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L64118)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF644-1`, L69298)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L69298)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CF676-5`, L73519)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L73519)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP17-2`, L85650)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L85650)
     - `à -> a[SCONJ] + a[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP17-2`, L85658)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L85658)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP21-3`, L86367)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L86367)
     - `à -> a[SCONJ] + a[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP80-3`, L97113)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L97113)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP163-3`, L110773)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L110773)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP180-7`, L114184)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L114184)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP188-1`, L115490)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L115490)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP209-8`, L120089)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L120089)
     - `na -> em[SCONJ] + a[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP224-1`, L122282)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L122282)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP232-3`, L123539)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L123539)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP239-4`, L124774)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L124774)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP245-6`, L126580)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L126580)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP256-1`, L128299)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L128299)
     - `na -> em[SCONJ] + a[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP266-3`, L129940)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L129940)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP274-11`, L131683)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L131683)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP276-3`, L132167)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L132167)
     - `na -> em[SCONJ] + a[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP282-5`, L133913)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L133913)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP285-5`, L134406)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L134406)
     - `no -> em[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP289-2`, L134960)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L134960)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP299-1`, L136543)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L136543)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP301-3`, L136937)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L136937)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP304-2`, L137428)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L137428)
     - `desta -> de[SCONJ] + esta[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP322-6`, L140693)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L140693)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP324-1`, L140954)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L140954)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP325-1`, L141082)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L141082)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP327-1`, L141397)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L141397)
     - `nas -> em[SCONJ] + as[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP335-9`, L142603)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L142603)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP342-6`, L143702)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L143702)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP342-7`, L143748)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L143748)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP350-3`, L145199)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L145199)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP352-3`, L145555)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L145555)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP352-5`, L145599)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L145599)
     - `da -> de[SCONJ] + a[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP356-3`, L146158)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L146158)
     - `dos -> de[SCONJ] + os[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP356-3`, L146163)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L146163)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP367-2`, L148554)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L148554)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP390-1`, L152220)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L152220)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP390-5`, L152423)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L152423)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP417-2`, L157966)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L157966)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP417-4`, L158094)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L158094)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP438-4`, L161499)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L161499)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP438-5`, L161523)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L161523)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP442-2`, L161876)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L161876)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP444-2`, L162583)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L162583)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP476-3`, L168044)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L168044)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP487-3`, L169638)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L169638)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP490-3`, L170166)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L170166)
     - `dos -> de[SCONJ] + os[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP501-4`, L172283)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L172283)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP503-4`, L172586)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L172586)
     - `das -> de[SCONJ] + as[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP503-4`, L172644)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L172644)
     - `Ao -> A[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP521-4`, L175404)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L175404)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP530-5`, L177226)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L177226)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP531-2`, L177346)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L177346)
     - `dos -> de[SCONJ] + os[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP531-6`, L177527)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L177527)
     - `nessa -> em[SCONJ] + essa[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP539-1`, L178844)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L178844)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP560-4`, L182101)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L182101)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP564-6`, L182784)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L182784)
     - `da -> de[SCONJ] + a[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP572-2`, L184412)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L184412)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP591-6`, L187948)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L187948)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP612-1`, L191622)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L191622)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP616-1`, L192505)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L192505)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP617-4`, L192735)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L192735)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP624-8`, L193755)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L193755)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP638-6`, L195479)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L195479)
     - `do -> de[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP657-3`, L198735)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L198735)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP657-5`, L198765)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L198765)
     - `ao -> a[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP658-5`, L198965)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L198965)
     - `destes -> de[SCONJ] + estes[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP680-3`, L202196)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L202196)
     - `no -> em[SCONJ] + o[DET]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP717-4`, L207967)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L207967)

2. **Indefinite `num` tagged `ADP+NUM` instead of `ADP+DET` (7 occurrences):**
   - Examples:
     - `Num → Em[ADP] + um[NUM]` in [`pt_bosque-ud-dev.conllu` (`sent_id = CP937-5`)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L23568-L23639)
     - `num → em[ADP] + um[NUM]` in [`pt_bosque-ud-dev.conllu` (`sent_id = CP1003-3`)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-dev.conllu#L35081-L35128)

3. **Unsplit slash conjunction `e/ou` (3 occurrences):**
   - Tokenized as a single `CCONJ` token instead of `e` + `/` + `ou`:
     - `e/ou` — [`pt_bosque-ud-train.conllu` (`sent_id = CF207-4`, L22498)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L22498)
     - `e/ou` — [`pt_bosque-ud-train.conllu` (`sent_id = CF361-2`, L38702)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L38702)
     - `e/ou` — [`pt_bosque-ud-train.conllu` (`sent_id = CF600-1`, L65035)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L65035)

4. **Cross-Portuguese note on `d'Água` (1 unsplit occurrence):**
   - Compared to `d' + água` in `GSD` and MWT `de + água` in `DANTEStocks`/`PPrincipe`:
     - `d'Água [unsplit PROPN]` — [`pt_bosque-ud-train.conllu` (`sent_id = CP198-4`, L117533)](https://github.com/UniversalDependencies/UD_Portuguese-Bosque/blob/036da549f7d74034c666c19c04e5150e305fe43d/pt_bosque-ud-train.conllu#L117533)

Thanks a lot for maintaining the treebank!
```

---

#### 8. `UD_Portuguese-PortJur` — [Open new issue ↗](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/issues/new)

**Suggested title:** `Tokenization: unsplit e/ou (9 cases) and D'Água`

```markdown
Hi! While conducting a cross-Romance tokenization and MWT harmonization audit across UD v2.19 treebanks, we noticed two tokenization items in `UD_Portuguese-PortJur`:

1. **Unsplit slash conjunction `e/ou` (9 occurrences):**
   - Tokenized as a single `CCONJ` token instead of `e` + `/` + `ou`:
     - `e/ou` — [`pt_portjur-ud-dev.conllu` (`sent_id = JURSTJ_DOC007_SENT0001`, L857)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-dev.conllu#L857)
     - `e/ou` — [`pt_portjur-ud-test.conllu` (`sent_id = JURLHB_DOC001_SENT0035`, L19130)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-test.conllu#L19130)
     - `e/ou` — [`pt_portjur-ud-train.conllu` (`sent_id = JURSTJ_DOC007_SENT0002`, L3064)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-train.conllu#L3064)
     - `e/ou` — [`pt_portjur-ud-train.conllu` (`sent_id = JURSTJ_DOC004_SENT0004`, L18199)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-train.conllu#L18199)
     - `e/ou` — [`pt_portjur-ud-train.conllu` (`sent_id = JURSTF_DOC010_SENT0001`, L26409)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-train.conllu#L26409)
     - `e/ou` — [`pt_portjur-ud-train.conllu` (`sent_id = JURMDP_DOC001_SENT0059`, L32216)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-train.conllu#L32216)
     - `e/ou` — [`pt_portjur-ud-train.conllu` (`sent_id = JURSTJ_DOC016_SENT0004`, L34396)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-train.conllu#L34396)
     - `e/ou` — [`pt_portjur-ud-train.conllu` (`sent_id = JURSTF_DOC017_SENT0001`, L36168)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-train.conllu#L36168)
     - `e/ou` — [`pt_portjur-ud-train.conllu` (`sent_id = JURJSP_DOC001_SENT0102`, L68806)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-train.conllu#L68806)

2. **Cross-Portuguese note on `D'Água` (1 unsplit occurrence):**
   - Split as `d' + água` in `GSD` and as MWT `de + água` in `DANTEStocks`/`PPrincipe`:
     - `D'Água [unsplit PROPN]` — [`pt_portjur-ud-train.conllu` (`sent_id = JURSTJ_DOC007_SENT0030`, L41995)](https://github.com/UniversalDependencies/UD_Portuguese-PortJur/blob/38ee6ec3b5f69b5c7a248e443472962b0d1e2d06/pt_portjur-ud-train.conllu#L41995)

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

---

## Internal Team Fixes (Maintained by Our Team)

These 6 treebanks are maintained directly by members of our working group — fix internally without opening external GitHub issues:

### Ludovica

- **#16 `UD_Italian-KIParlaForest`** — Corrupt MWT span (`12-13 dal → 12 il[DET] + 13 traffico[NOUN]`):
  - [`it_kiparlaforest-ud-train.conllu` (`sent_id = PBB004_605_606`)](https://github.com/UniversalDependencies/UD_Italian-KIParlaForest/blob/d11ff16390868b32312bb43fde733abdc86a8cab/it_kiparlaforest-ud-train.conllu#L5524-L5550)

### Natasha

- **#12 `UD_Old_Occitan-CorAG`** — Synthetic hyphens injected in **1,597** unhyphenated MWTs (`del → de- + -lo`, `au → a- + -lo`; compare `CronOc` `del → de + lo`):
  - [`pro_corag-ud-dev.conllu` (`sent_id = 1214-1342_Deux_1_1_7_103_1`)](https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG/blob/637d223a136b8eaefcebc41b01b1e368176ba63e/pro_corag-ud-dev.conllu#L1-L67)
  - [`pro_corag-ud-dev.conllu` (`sent_id = 1214-1342_Deux_1_1_7_105_1`)](https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG/blob/637d223a136b8eaefcebc41b01b1e368176ba63e/pro_corag-ud-dev.conllu#L125-L150)
- **#13 `UD_Old_Occitan-CronOc`** — Missing `SpaceAfter=No` on **746** trailing-apostrophe proclitics (`l'`, `d'`, `qu'`):
  - [`pro_cronoc-ud-dev.conllu` (`sent_id = 13th_Lagrasse_1231`)](https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc/blob/ba1dbb274bf12c18b17495e801a9bf3b18d301bf/pro_cronoc-ud-dev.conllu#L38-L58)
  - [`pro_cronoc-ud-dev.conllu` (`sent_id = 13th_Lagrasse_1233`)](https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc/blob/ba1dbb274bf12c18b17495e801a9bf3b18d301bf/pro_cronoc-ud-dev.conllu#L78-L136)
- **#19 `UD_French-ALTS`** — Missing `SpaceAfter=No` on **779** trailing-apostrophe proclitics (`l'`, `d'`, `qu'`):
  - [`fr_alts-ud-dev.conllu` (`sent_id = 1578_Terrien_1_22_1_2_1`)](https://github.com/UniversalDependencies/UD_French-ALTS/blob/9b690dcc8fa4a600f01cd924e84af63c71ca3e1d/fr_alts-ud-dev.conllu#L4868-L4921)
  - [`fr_alts-ud-dev.conllu` (`sent_id = 1578_Terrien_1_22_1_2_2`)](https://github.com/UniversalDependencies/UD_French-ALTS/blob/9b690dcc8fa4a600f01cd924e84af63c71ca3e1d/fr_alts-ud-dev.conllu#L4923-L4957)
- **#20 `UD_Old_French-ALTM`** — Missing `SpaceAfter=No` on **424** trailing-apostrophe proclitics (`l'`, `d'`, `qu'`):
  - [`fro_altm-ud-test.conllu` (`sent_id = 1314_Atir_1_1_1_1_1`)](https://github.com/UniversalDependencies/UD_Old_French-ALTM/blob/4edc7cfc96e1da3cfad21a819952f9506b5acf87/fro_altm-ud-test.conllu#L1-L77)
- **#21 `UD_Middle_French-ALTM`** — Missing `SpaceAfter=No` on **180** trailing-apostrophe proclitics (`l'`, `d'`, `qu'`):
  - [`frm_altm-ud-test.conllu` (`sent_id = 1425_Style_1_1_1_1_1`)](https://github.com/UniversalDependencies/UD_Middle_French-ALTM/blob/81d9b2490cc601133d706463cc3c74aecc3d21bd/frm_altm-ud-test.conllu#L1-L111)
