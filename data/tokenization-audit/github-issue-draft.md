# [Tokenization] Pan-Romance harmonization: MWTs, word-internal punctuation, apostrophes, hyphens, compounds & sentence splitting

> **Context:** Following a systematic empirical audit of all **51 curated Romance UD v2.19 treebanks** (14 varieties, 296,667 sentences, 6,696,323 words), this issue gathers six concrete tokenization and segmentation divergences where current Romance guidelines and treebanks clash — both across languages and *within* the same language.
>
> **Full tables, 51-treebank stats, and full MWT vocabularies:**
> - Summary report & tables: [`data/tokenization-audit/tokenization-report.md`](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/tokenization-report.md)
> - Full MWT vocabularies (all 14 languages / 51 treebanks): [`mwt_full_vocabulary_by_lang.tsv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/mwt_full_vocabulary_by_lang.tsv) · [`mwt_full_vocabulary_by_tb.tsv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/mwt_full_vocabulary_by_tb.tsv) · [`mwt_adp_combinations.tsv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/mwt_adp_combinations.tsv)
> - Reproducible audit script: [`scripts/audit_tokenization.py`](https://github.com/ellepannitto/romance-annotation/blob/main/scripts/audit_tokenization.py)

---

## 1. Multiword Tokens (MWTs) & `ADP` Combinations

**What we observe across 51 treebanks (258,070 MWTs; 48/51 TBs; 0 in `ro`):**
- **Core `ADP+DET`** contractions are split almost everywhere (`ca`, `es`, `fr`, `gl`, `it`, `pt`, `lij`, `oc`, `scn`, `fro`, `frm`, `pro`), except `sc` (0 `ADP+DET` MWTs) and `ro` (enclitic definite suffix).
- **Non-`DET` `ADP` contractions** vary sharply in scope:
  - `ADP+PRON`: `pt` (2,067: `dele`, `disso`), `gl` (170: `deles`, `nel`), `pro` (107: `dequeres`, `auquoal`), `fr`/`frm`/`fro` (111: `auquel`, `duquel`, `desquieulx`), `scn` (`pircui`).
  - `ADP+ADV`: `pt` (155: `daí`, `daqui`, `dali`, `donde`), `pro` (5: `en-la`, `dequi`), `scn` (2: `dunni`).
  - `ADP+NUM` / `ADP+ADJ` / `ADP+ADP` / `ADP+NOUN` / `PRON+ADP`: `pt` (`dum`/`num` tagged `NUM` vs. `DET`; `noutros`; `dentre`; `d'água`), `it-Old` (`meco=me+con`, `seco`, `teco`, `dallato=da+il+lato`), `scn` (`'ncapu`).
- **Representation bugs within languages:**
  - `pt-CINTIL` appends a spurious trailing underscore to **32,116** ADP subtokens (`do -> de_ + o`, `no -> em_ + o`), unlike the other 9 `pt` treebanks.
  - `pro-CorAG` injects synthetic hyphens into **1,597** unhyphenated MWTs (`deu -> de- + -lo`, `au -> a- + -lo`), unlike `pro-CronOc` (`del -> de + lo`).
  - Stale documentation: `it/tokenization.md`, `gl/tokenization.md`, and `fro/index.md` still claim no MWTs / unsplit contractions.

**Questions for discussion:**
1. Should we agree on a **clean canonical form principle** for MWT subtokens (no artificial underscores like `de_` and no synthetic hyphens like `de-`/`-lo` when not present in orthography)?
2. For borderline contractions (`ADP+ADV` like `daí`/`donde`, `ADP+ADP` like `dentre`, `ADP+indefinite` like `dum`/`ôn`, `PRON+ADP` like `meco`, conditional partitive `du`/`des`), should we define a shared Romance criterion (e.g., transparent morphosyntactic fusion vs. lexicalized adverbs)?

---

## 2. Syntactic Words Containing Punctuation (`upos != PUNCT`)

**What we observe (268,546 tokens across 51 TBs):**
Beyond apostrophes and hyphens, non-`PUNCT` words contain:
- **Periods**: abbreviations (`M.`, `art.`, `etc.`, `hab.`, `a.C.`), thousands separators (`3.000`), and medieval Roman numerals wrapped in dots (`.i.`, `.XX.`, `.Ma.` in `fro`/`frm`/`pro`/`fr-ALTS`).
- **Commas**: decimals (`2,5`, `19,30`).
- **Middle dot (`·`)**: Catalan *ela geminada* (`col·laboració`, 1,301) and Old French enclitics (`·l`, `·s`, 51).
- **Slashes / colons**: dates (`29/09/73`), legal codes (`268/73`, `72/462/CEE`), times (`11:00`), `c/` & `e/ou` (`pt`), URLs, and social-media emoticons (`:)`, `:-)`).
- **Brackets**: medieval philological brackets (`[que]`, `aag[i]é`), gender-inclusive forms (`traité(e)`), anonymization (`[TOWN_NAME]`), and unsplit list labels (`a)`, `1)`).
- **Spaces inside words**: `fr` (260, mostly formatted numbers like `10 000`), rare elsewhere (`es` 9, `gl` 1, `pt` 1).

**Questions for discussion:**
1. Should we adopt a **unified Romance whitelist** for punctuation allowed inside non-`PUNCT` tokens (orthographic letters like `l·l`, abbreviations with `.`, numeric/date/time formats, URLs/handles/emoticons, philological brackets) while requiring list markers (`a)`, `1)`), trailing quotes/colons (`Fonte:`, `Cunqueiro:`), and `e/ou` to be consistently tokenized?
2. Should formatted numbers with spaces (`10 000`) be allowed pan-Romance (as in UD General & `fr`) or avoided?

---

## 3. Apostrophe Splitting: Where Does `'` Lie?

**What we observe:**
- **Elision (final vowel drop on left word) → LEFT attachment** is nearly universal (>82,000 cases across `ca`, `fr`, `it`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`): `l' + homme`, `d' + un`, `c' + est`, `qu' + il`, `s' + arte`.
- **Apheresis / enclisis (initial vowel drop on right word) → RIGHT attachment**: `scn` (`'na`, `'n`, `'nta`), `sc` (`'e`, `'idda`), `it`/`it-Old` (`'l`, `'n`, `'90`), `ca` (`'n`, `'ls`, `'l`), `oc` (`Que + 'm`, `se + 'n`), `pro` (`'l`, `'ls`), English `'s` (`King + 's`).
- **Divergences & bugs:**
  - **Inside MWTs**: modern `it` keeps `'` (`dell' -> di + l'`, 6,932), whereas `it-Old` elides it (`a' -> a + il`, `de' -> di + il`, 189) or splits it standalone (`de' -> de + '`, 7). `ca-AnCora` mostly elides `'` (`anar-se'n -> anar + se + ne`, 59) but keeps it in 3 cases (`interrompre's -> interrompre + 's`). `pt` handles `d'água` 3 ways (unsplit `d’água` 14, split `d' + água` 4, MWT `de + água` 2).
  - **Lexicalized unsplit forms**: `fr` keeps `aujourd'hui`, `l'on`, `c'est-à-dire`, `quelqu'un` unsplit; `fro` keeps `l'en`; `oc` keeps `pr'aquò`, `l'òm`; proper nouns (`D'Alema`, `d'Esquadra`, `Moody's`) vary.
  - **Missing `SpaceAfter=No` bug**: `it-MarkIT` (543/543), `fro-ALTM` (585/585), `frm-ALTM` (255/255), `pro-CronOc` (308/308), and `fr-ALTS` (566/1,231) omit `SpaceAfter=No` after trailing-apostrophe proclitics.

**Proposed pan-Romance rule to discuss:**
- **Phonological-host rule (matching `sc`/`scn`/`fr`/`it`/`lij`):** attach `'` to whichever word underwent vowel deletion — **left** for elision (`l'`, `d'`, `qu'`, `dell' -> di + l'`) and apocope (`po'`, `va'`), **right** for apheresis (`'na`, `'e`, `'l`) and enclitics (`'m`, `'n`, `'s`). Never emit `'` as a standalone `PUNCT` token when it marks elision/apheresis.
- Require `SpaceAfter=No` on all attached apostrophe splits (fixing `MarkIT`, `ALTM`, `CronOc`, `ALTS`) and standardize straight vs. curly apostrophes where possible.
- Agree on the finite list of lexicalized unsplit exceptions per language (e.g. `aujourd'hui`, `quelqu'un`, `c'est-à-dire` — what about `l'on`?).

---

## 4. Hyphen (`-`) Splitting: Where Does `-` Lie?

**What we observe — a 5-way split across (and inside!) Romance languages:**
1. **Removed inside an MWT** (`X-Y -> X + Y`): `ca` (1,138: `fer-ho -> fer + ho`), `gl-CTG` (221: `se-lo -> ser + o`), `lij` (120: `a-o -> à + o`, `pe-o -> pe + o`), **9/10 `pt` treebanks** (3,574: `pode-se -> pode + se`).
2. **Kept on the RIGHT inside an MWT** (`X-Y -> X + -Y`): **`pt-CINTIL` only** (1,752: `Trata-se -> Trata + -se`) — clashing with the other 9 `pt` treebanks!
3. **Kept on the RIGHT without MWT** (`X` + `-Y`, `SpaceAfter=No`): **`fr`** (1,262: `est + -ce`, `a + -t-il`), **`oc`** (46: `daisha + -me`), and **`ro`** when the right clitic is shortened (`să + -i`, `să + -l`, `nu + -i` — 17,742).
4. **Kept on the LEFT without MWT** (`X-` + `Y`, `SpaceAfter=No`): **`ro`** when the left clitic/preposition is shortened (`s- + a`, `într- + o`, `dintr- + o` — 16,863). *(Note: `ro/index.md` erroneously claims `-` is tokenized as a standalone token in `ne-am`, `v-ați`, which never happens in the data; `ro-Nonstandard` also alternates `s- + au` 1,082 vs. `s + -au` 707!)*
5. **Standalone `-` (`PUNCT`) token** (`X + - + Y`): ranges, scores, proper names, and occasional coordinative compounds (`it-ISDT` 201, `pt-DANTEStocks` 582, `ro-SiMoNERo` 141, `fr-GSD` 55, `gl-TreeGal` 7 inside MWTs).

**Questions for discussion:**
1. For **hyphenated clitics** (`pode-se`, `fer-ho`, `daisha-me`, `vient-il`, `s-a`, `să-i`), should we:
   - **Option A (MWT without hyphen, as in `ca`, `gl`, `lij`, 9/10 `pt`)**: `X-Y -> X + Y`, maximizing parallelism with unhyphenated enclitics (`es`/`it`/`gl`/`sc`/`scn`: `hacerlo`, `mangiarlo`)? *(What about French `-t-il` and Romanian `s-a`/`într-o`?)*
   - **Option B (No MWT, hyphen attached to the clitic/bound element, as in `fr`, `oc`, `ro`)**: `X + -Y` or `X- + Y` with `SpaceAfter=No`, reserving MWTs strictly for cases where spelling/morphology changes (like `fi-lo -> fiz + o`, `se-lo -> ser + o`, `a-o -> à + o`)?
2. At minimum, should intra-language inconsistencies (`pt-CINTIL` `Trata + -se` vs. other 9 `pt` TBs `pode + se`; `ro-Nonstandard` `s- + au` vs. `s + -au`; `ro/index.md` stale rule; `pro-CorAG` synthetic hyphens) be harmonized?

---

## 5. Hyphenated Compounds: Portuguese Docs vs. All Other Romance Languages

**What we observe:**
- `pt/index.md` currently states that hyphenated compounds *should be split via MWT without the hyphen* (`homen-aranha -> homen + aranha`).
- **Empirical reality:**
  - **Even Portuguese does NOT do this**: all 10 `pt` treebanks keep **5,600 hyphenated lexical compounds as single tokens** (`sexta-feira`, `segunda-feira`, `primeiro-ministro`, `quinta-feira`, `pré-histórico`), with only **~10 genuine lexical compound MWTs** in the entire 1.68M-word corpus (`pt-Bosque` ~6, `pt-PUD` 2, `pt-PetroGold` 2).
  - **Zero other Romance languages split hyphenated compounds via MWT**: all 13 others keep lexical hyphenated compounds unsplit (`fr` 4,014, `ro` 1,198, `ca` 972, `es` 540, `it` 236, `gl` 155, etc.), splitting only occasional appositive/coordinative/range pairs with a **standalone `-` (`PUNCT`)** token (`costi - efficacia`, `ciencia - ficción`, `contrat - type`, `2000 - 2006`).

**Proposed pan-Romance rule to discuss:**
- **Keep lexicalized hyphenated compounds (and prefixed forms like `pré-histórico`, `vice-président`, `ex-presidente`, `nord-americana`, `sexta-feira`, `e-mail`) as SINGLE syntactic words** across all Romance languages (aligning `pt/index.md` with actual Portuguese and pan-Romance practice and UD's lexicalist principle).
- Allow splitting with a **standalone `-` (`PUNCT`)** only for non-lexicalized syntactic coordination/ranges/routes (`2000 - 2006`, `Paris - Lyon`, `costi - efficacia`, `franco - monegasco`) — never via hyphen-stripping MWTs.
- *(Follow-up question for Syntax §3.4: align what space-separated constructions take `compound` vs. `nmod`/`amod`/`flat`/`fixed`.)*

---

## 6. Sentence Splitting

**What we observe — 6 incompatible regimes across 51 treebanks:**
1. **Strict orthographic sentence (`.` / `?` / `!`)**: `ca-AnCora`, `es-AnCora`, `ro-SiMoNERo`, `pt-Porttinari`, `pt-PortJur` (mean 50.5 words, max 451!), PUDs.
2. **Splitting on `:` and `;`**: documented in `it/tokenization.md` and frequent in `it-ISDT` (5.4% `:`, 2.7% `;`), `it-MarkIT` (7.0% `:`, 4.6% `;`), `it-ParlaMint`, `it-ParTUT`, `fr-ParTUT`, `sc-ContSar`, and historical TBs (`fro-ALTM` 16.6% `;`, `pro-CorAG` 12.5% `;`).
3. **Clause-based splitting ignoring punctuation**: `fro-PROFITEROLE` (documented: 1 main clause per tree; 30.9% lowercase starts) & `frm-PROFITEROLE` (42.5% lowercase starts).
4. **Spoken/prosodic segmentation (3 styles)**: `it-KIParlaForest` (0% punct, 100% lowercase), `fr-ParisStories`/`fr-Rhapsodie` (synthetic final `.`/`?`, 97–99% lowercase), `es-COSER` (orthographic with 10.6% internal `...`/`?`).
5. **Unsplit whole-post social media**: `it-TWITTIRO` (64.9% internal terminal punct, 140.9 `parataxis`/100s), `it-PoSTWITA` (41.3%, 150.6 `parataxis`/100s), `pt-DANTEStocks` (46.5%, 166.6 `parataxis`/100s).
6. **Direct speech, headings & metadata**: quoted speech with internal `!`/`?`/`.` kept inside one tree (`scn-STB` 16.4%, `it-Old` 8.9%, `pt-PPrincipe` 7.1%); unpunctuated titles/list items (`pt-CINTIL` 23.9%, `fr-Sequoia` 18.3%, `pt-PetroGold` 14.9%); only **14/51** TBs mark `# newdoc` and **4/51** mark `# newpar`.

**Questions for discussion:**
1. **Colon (`:`) and semicolon (`;`)**: for modern written prose, should we recommend **NOT splitting** on `:` / `;` (keeping one orthographic sentence, using `parataxis` if needed), or explicitly allow splitting on `;` / `:` when introducing independent clauses/lists?
2. **Genre-specific sub-guidelines**: should we define explicit genre profiles for:
   - **Written standard prose** (orthographic sentences + how to handle reported speech with internal `?`/`!` and headings/list items),
   - **Spoken corpora** (prosodic/macrosyntactic units vs. turns; whether to add synthetic punctuation),
   - **Social media** (splitting multi-sentence posts vs. preserving tweet-level boundaries with `# newdoc`),
   - **Medieval/historical corpora** (clause-based segmentation where manuscripts lack punctuation)?
3. **Document/paragraph metadata**: should `# newdoc` / `# newpar` be recommended whenever multi-sentence units (tweets, dialogue turns, list items, medieval clauses) are split across trees?

---

### Next Steps
Please comment on each numbered point (1–6) with your preferred option or language-specific constraints so we can record agreed decisions in [`docs/incubator/01-tokenization.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/incubator/01-tokenization.md).
