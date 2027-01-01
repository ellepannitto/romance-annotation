# 1.1. Tokenization and word segmentation — Romance Unified Draft

[← Incubator Overview](/incubator/) · [Compare Existing Romance Docs](/ud-structure/01-tokenization) · [Treebank Issue Tracker](/incubator/treebank-issues) · [UD General Guideline ↗](https://universaldependencies.org/u/overview/tokenization.html)

> **Status:** `Draft` · **UD Group:** Basic principles · **Lead / Reviewers:** Ludovica *(draft in progress)*

## 1. Reference & Empirical Links

- **UD General baseline:** UD adopts a **lexicalist** notion of syntactic word distinct from orthographic tokens. Multi-word tokens (`i-j` lines in CoNLL-U) split clitics and morphophonological contractions (e.g. preposition + article fusions) into separate syntactic words; words with spaces are allowed only for closed classes such as formatted numbers.
- **Cross-Romance documentation comparison:** [1.1. Tokenization and word segmentation](/ud-structure/01-tokenization)
- **Empirical 51-treebank tokenization audit & upstream issues:** [1.1. Tokenization & Sentence-Splitting Audit](/ud-structure/audits/01-tokenization) · [Treebank Issue Tracker](/incubator/treebank-issues)
- **Empirical Grew query results (51 treebanks):** [16. Foreign expressions, typos & spoken disfluencies](/ud-structure/05-typos?id=q16-foreign-and-typos), [18. Regional, historical & morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)](/ud-structure/14-syntactic-relations?id=q18-regional-and-historical-extensions)
- **Typological background (*Oxford Guide*):** [03. Tonic & clitic pronouns](/oxford-romance/phenomena/03-pronouns-and-clitics) · [02. Nominal group, case & gender](/oxford-romance/phenomena/02-nominal-group-case-gender) · [01. Morphology, compounding & lexicon](/oxford-romance/phenomena/01-morphology-and-lexicon)

---

## 2. Draft Pan-Romance Guidelines & Harmonization Issues

*(Click **Edit this page on GitHub ↗** in the top banner to refine proposals, add CoNLL-U examples, or leave `@Note<YourName>: ...` comments directly below any section.)*

### 2.1 General word delimitation and punctuation exceptions

- Words are generally delimited by whitespace or punctuation; typographical punctuation attached to a word is tokenized as separate `PUNCT` tokens (`SpaceAfter=No` in `MISC`). Words with spaces are restricted to closed classes (e.g., formatted numbers).
- **Exceptions kept as a single token** (which may contain internal/final punctuation, or whitespace where noted):
  - **Abbreviations** with word-final or word-internal periods:
    - *Examples:* `ca` *M.*, *etc.* · `es` *hab.*, *etc.* · `fr` *M.*, *etc.*, *J.-C.* · `gl` *etc.*, *a.* · `it` *n.*, *art.* · `pt` *art.*, *al.*, *D.* · `ro` *art.*, *nr.* · `lij` *qd.* · `oc` *etc.* · `sc` *a.C.*, *it.* · `scn` *S.* · `fro` *ij.* · `frm` *etc.*, *X.* · `pro` *ss.*, *&c.*
  - **Acronyms** (with or without internal periods):
    - *Examples:* `ca` *S.A.*, *PSC* · `es` *S.A.*, *EEUU* · `fr` *S.A.*, *ONU* · `gl` *S.A.*, *BNG* · `it` *U.S.A.*, *DPR* · `pt` *S.A.*, *EUA* · `ro` *O.N.U.*, *U.E.* · `lij` *G.B.* · `oc` *DVD*, *FM* · `sc` *A.C.* · `pro` *W.A.* *(not attested in `scn`, `fro`, `frm`)*
  - **URLs, email addresses, usernames/handles, and related web expressions:**
    - *Examples:* `ca` `www.aeat.es` · `es` `www.iber-x.com` · `fr` `criticusleblog@gmail.com`, `http://www.papa66.com` · `gl` `manuelmaria@as-pg.com`, `www.xunta.es` · `it` `@user` · `pt` `http://t.co/kgt1YiTbF7`, `@Live_Trade` · `ro` `buonoserv@yahoo.com`, `www.3edo.com` *(not attested in `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`)*
  - **Numerical expressions**, including dates, times, decimal/thousands-formatted numbers, percentages, telephone numbers, and numbers containing spaces as thousands separators (where permitted by language orthography):
    - *Examples:* `ca` *3.000*, *11:00* · `es` *10.000*, *9:30* · `fr` *50 000*, *2,5*, *16:30* · `gl` *100.000*, *687 614 874* · `it` *29/09/73*, *4.755.000*, *19,30* · `pt` *31/12/2013*, *1,5* · `ro` *0.5*, *7:30* · `oc` *2,70*, *+33_(0)5_61_04_49_24* · `sc` *150.000* · `scn` *'62* · `pro` *1.* *(none attested with internal punctuation/spaces in `lij`, `fro`, `frm`)*
    - @NoteLudovica: `pt` currently forbids them but why? It can happen, I think this is general enough as a rule
  - **List markers** combining a letter or numeral with a closing parenthesis:
    - *Examples:* `it` *3)* · `pt` *a)*, *b)* · `ro` *1)* *(same rule applies pan-Romance whenever list labels occur)*
  - **Multi-character punctuation marks** treated as one `PUNCT` token (ellipsis):
    - *Examples:* `ca` *...* · `es` *...* · `fr` *…* / *...* · `gl` *...* · `it` *...* / *…* · `pt` *...* / *…* · `ro` *...* / *…* · `lij` *...* · `oc` *...* / *…* · `sc` *...* · `scn` *…* / *...* · `pro` *…* / *...* *(not attested in `fro`, `frm`)*
  - **Prohibition:** Multi-word tokens (`i-j` lines) must **never** be used merely to detach adjacent punctuation (such as quotes, brackets, or exclamation marks); detach punctuation directly as separate `PUNCT` tokens with `SpaceAfter=No`.
    - @NoteAudit: `gl-TreeGal` currently violates this rule in **22 MWTs** containing `PUNCT` (e.g., `'garcía → ' + garcía`, `deus! → deus + !`, `(...) → ( + ... + )`, `coruña-ferrol → coruña + - + ferrol`), plus an isolated case in `es` (`'matarte' → ' + matar + te + '`) — tracked in [Treebank Issue Tracker (#1, #3)](/incubator/treebank-issues).
  - **Gender-inclusive and parenthetical morphological forms:**
    - *Examples:* `fr` *traité(e)*, *AUTRE(S)* · `gl` *(in)cultura* · `it` *(dis)avanza* · `pt` *o(s)*, *tratamento(s)* · `pro` *las(quas)* *(same rule applies pan-Romance where used)*
  - **Language-specific word-internal orthographic signs** that belong to the spelling of a single word:
    - `ca`: *ela geminada* `·` in *col·laboració*, *instal·lacions*
    - `fr` / `fro` / `oc`: closed list of lexicalized words with internal apostrophe that are not split (`fr` *aujourd'hui*, *quelqu'un*, *c'est-à-dire*; `fro` *l'en*; `oc` *pr'aquò*, *l'òm*)
      - @NoteLudovica: In `fr`, unsplit internal-apostrophe forms in UD v2.19 include `l'on` (104 — *borderline: should `l'on` be split?*); similarly `fro` keeps `l'en` (69) and `oc` keeps `pr'aquò` and `l'òm`, are they ok?
    - `fro` / `frm` / `pro`: historical/philological conventions in medieval corpora, such as dot-wrapped Roman numerals (`fro` `.i.`, `frm` `.XX.`, `pro` `.Ma.`), editorial brackets (`fro` `[que]`, `aag[i]é`; `pro` `(occupet)`), and Old French enclitic *point médian* (`fro` `·l`, `·s`, `·il`).

---

### 2.2 Apostrophes (elision, apheresis, and apocope)

- When an apostrophe marks **phonological reduction** (rather than quotation), it is **not** tokenized as a standalone `PUNCT` token; it stays attached to the word that underwent reduction:
  - **Elision** (loss of a final vowel) → attached to the **left** word, with `SpaceAfter=No` in `MISC`:
    - *Examples:* `ca` `d'` + `un`, `l'` + `any` · `es` `d'` + `Or` *(names/loans)* · `fr` `c'` + `est`, `l'` + `école` · `it` `c'` + `è`, `l'` + `Italia` · `pt` `d'` + `água`, `D'` + `Alessandro` · `ro` `d’` + `al`, `pân'` + `o` · `lij` `l'` + `é`, `l’` + `erbo` · `oc` `d'` + `un`, `l'` + `occitan` · `sc` `s'` + `arte`, `un'` + `ecantu` · `scn` `cc'` + `era`, `l'` + `occhi` · `fro` `qu'` + `il`, `s'` + `en` · `frm` `qu'` + `il`, `c'` + `est` · `pro` `s'` + `en`, `l'` + `autre` *(not productive in `gl`)*
  - **Apheresis / enclitic vowel drop** (loss of an initial vowel) → attached to the **right** word:
    - *Examples:* `ca` `'n`, `'ls`, `'s` · `it` `'l`, `'n`, `'90` · `ro` `’nsori`, `’ncă` · `oc` `Que` + `'m`, `se` + `'n`, `'s` · `sc` `'e`, `'idda` · `scn` `'na`, `'n`, `'un` · `nap` `'nu`, `'e` · `pro` `'l`, `'ls`, `'s` *(plus foreign `'s` in `es`/`fr`/`pt`; not attested in `gl`, `lij`, `fro`, `frm`)*
  - **Apocope** (loss of a final vowel/syllable) → attached to the **left** word:
    - *Examples:* `it` `po'`, `va'` · `ro` `pân'`, `făr'` · `sc` `ind'` · `scn` `cu'`, `va'`, `fa'` *(not productive in `ca`, `es`, `fr`, `gl`, `pt`, `lij`, `oc`, `fro`, `frm`, `pro`)*
- **Inside MWTs:** consistent with the phonological-host rule, keep the apostrophe on the elided subtoken (`dell' → di + l'`, `all' → a + l'`), and never emit `'` as a standalone subtoken inside an MWT. When an entire contracted word is dropped to a bare apostrophe (e.g., Old Italian apocopated plural articulated prepositions `de' Troian` = *dei*, `a' dèi` = *ai*, `co' suoi` = *coi*), reconstruct the full subtoken form inside the MWT (`di + i`/`il`, `a + i`/`il`, `con + i`/`il`) rather than using `'` as the subtoken's `FORM`.
  - *Examples:* `ca` `anar-se'n → anar + se + ne` · `it` `dell' → di + l'`, `all' → a + l'` *(and `it-Old` `de' → di + il`)* · `lij` `dell' → di + l'` · `pt` `d'água → de + água` *(rare)* · `scn` `d''u → di + lu` · `pro` `de-l' → de + l'` *(N/A in `es`, `fr`, `gl`, `ro`, `oc`, `sc`, `fro`, `frm`)*
  - @NoteLudovica: Divergences inside MWTs: `it-Old` emits `'` as a standalone `DET` subtoken in 7 cases (`de' → de + '`) and expands plural apocopated contractions to singular `il` (`a' → a + il`, `de' → di + il`, 154 cases vs. `i` in 24) — tracked in [Treebank Issue Tracker (#14)](/incubator/treebank-issues).
  - @NoteLudovica: `ca-AnCora` usually elides `'` (`anar-se'n → anar + se + ne`, 59) but keeps it in 3 cases (`interrompre's → interrompre + 's`); `scn-STB` elides `''` in MWTs (`d''u → di + lu`) but leaves `d' + 'u` non-MWT in 2 cases. Portuguese `d'água` (3 different treatments across treebanks) is tracked in [Treebank Issue Tracker (#4, #6–#10)](/incubator/treebank-issues).

---

### 2.3 Hyphens: lexical compounds, ranges/coordinations, and hyphenated clitics

- **UD General baseline:** UD's lexicalist principle treats morphologically formed compounds as single syntactic words; punctuation separating independent syntactic units is tokenized separately.
- Hyphenated sequences fall into **three distinct categories** that must not be conflated:
  1. **Lexicalized hyphenated compounds, prefixed words, and hyphenated proper names → single token** (empirically shared across all 14 Romance languages, and theoretically grounded in the morphological status of Romance compounds — Forza & Scalise, [Ch. 29 §29.1–§29.3](/oxford-romance/phenomena/01-morphology-and-lexicon); Rainer, Ch. 28 §28.2). Never split lexical compounds via MWTs.
     - *Examples:* `ca` *nord-americana*, *Carod-Rovira* · `es` *Coca-Cola*, *Alvarez-Cascos* · `fr` *États-Unis*, *sous-marin* · `gl` *PSdeG-PSOE*, *Timbre-Real* · `it` *centro-sinistra*, *nord-est*, *sud-orientale*, *ex-senatore* · `pt` *sexta-feira*, *primeiro-ministro*, *pré-histórico* · `ro` *într-adevăr*, *tele-ecran* · `lij` *franco-belga* · `oc` *mièg-professional*, *Pirenèus-Mediterranèa* · `sc` *radio-batteria*, *Saint-Rémy* · `scn` *ticchi-tacchi* · `fro` *Jesu-Crist* · `frm` *Saint-Pol*, *Nostre-Dame* · `pro` *Entre-dos-Mars*, *Toutes-bets*
     - @NoteLudovica: `pt/index.md` currently prescribes MWT splitting for hyphenated compounds (`homen-aranha → homen + aranha`); in UD v2.19, `pt` keeps **5,600** compounds as single tokens vs. only ~10 genuine lexical compound MWTs (`pt-Bosque`, `pt-PUD`, `pt-PetroGold`) — see [Audit §5.2 Portuguese Breakdown](/ud-structure/audits/01-tokenization?id=_52-per-treebank-breakdown-of-portuguese-all-10-treebanks) · [Run Grew query ↗](https://universal.grew.fr/?request=pattern%20%7B%20X%20%5Bform%3Dre%22.%2B-.%2B%22%2C%20upos%3DNOUN%7CADJ%7CPROPN%7CADV%5D%20%7D&clust1_key=X.form).
  2. **Non-lexicalized ranges, routes, scores, and ad-hoc syntactic coordinations → hyphen as a separate `PUNCT` token** (`X` + `-` + `Y`, using `SpaceAfter=No` if unspaced in the original text).
     - *Examples:* `es` *Joliot - Curie*, *ciencia - ficción* · `fr` *2000 - 2006*, *Paris - Lyon* · `gl` *Joliot - Curie* · `it` *2000 - 2006*, *PPE - DE*, *costi - efficacia* · `pt` *ações - Gráfico*, *diário - 16h* · `ro` *III - IV*, *20 - 30* · `sc` *1700 - 1714*, *spanniolu - asburgicu* *(same rule applies pan-Romance)*
  3. **Hyphenated clitics** *(reflecting prosodic rather than syntactic attachment — Pescarini, [Ch. 45 §45.3](/oxford-romance/phenomena/03-pronouns-and-clitics); Alsina, [Ch. 21 §21.5.1](/oxford-romance/languages/21-catalan); [Romanian, Ch. 8 §8.4.4.2](/oxford-romance/languages/08-romanian); Roberts, [Ch. 48](/oxford-romance/phenomena/03-pronouns-and-clitics))*:
     - @NoteLudovica: currently divergent across Romance languages. To decide:
       - **Option A (MWT without hyphen, as in `ca`, `gl`, `lij`, 9/10 `pt`):** `X-Y → X + Y` (`fer-hi → fer + hi`, `dão-se → dão + se`), maximizing syntactic parallelism with unhyphenated enclitics (`es` *hacerlo*, `it` *mangiarlo*).
       - **Option B (No MWT, hyphen attached to bound/clitic element, as in `fr`, `oc`, `ro`):** `X` (`SpaceAfter=No`) + `-Y` (`Sont` + `-ils`, `Diga` + `-me`) or `X-` (`SpaceAfter=No`) + `Y` (`s-` + `a`), reserving MWTs strictly for cases with orthographic/morphological alternation (`pt` *fi-lo → fiz + o*, mesoclisis *contar-lhe-ei*, `gl` *desenvolve-lo → desenvolver + o*, `lij` *a-o → à + o*).

```conllu
# Option A (MWT removing hyphen — ca-AnCora / pt-Bosque)
2-3	dão-se	_	_	_	_	_	_	_	_
2	dão	dar	VERB	_	Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	0	root	_	_
3	se	se	PRON	_	Case=Acc|Gender=Fem|Number=Plur|Person=3|PronType=Prs	2	expl	_	_

# Option B (No MWT, hyphen on clitic — fr-GSD / oc-TTB)
1	Sont	être	AUX	_	Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	3	cop	_	SpaceAfter=No
2	-ils	lui	PRON	_	Case=Nom|Gender=Masc|Number=Plur|Person=3|PronType=Prs	3	nsubj	_	_
```

---

### 2.4 Multiword tokens (MWTs)

All Romance varieties systematically use MWTs for two core morphosyntactic classes:
  1. **Preposition + definite article contractions (`ADP + DET`)** *(prenominal `ILLE`/`IPSE` articles — Giusti, [Ch. 30 §30.3](/oxford-romance/phenomena/02-nominal-group-case-gender); Dragomirescu & Nicolae, Ch. 56 §56.2.1.3)*:
     - *Examples:* `ca` *del* (`de + el`), *al* (`a + el`) · `es` *del* (`de + el`), *al* (`a + el`) · `fr` *du* (`de + le`), *au* (`à + le`), *des* (`de + les`) · `gl` *do* (`de + o`), *da* (`de + a`), *no* (`en + o`) · `it` *del* (`di + il`), *della* (`di + la`), *all'* (`a + l'`) · `pt` *do* (`de + o`), *da* (`de + a`), *no* (`em + o`) · `lij` *do* (`de + o`), *inta* (`inte + a`), *a-o* (`à + o`) · `oc` *del* (`de + lo`), *al* (`a + lo`), *dau* (`de + lo`) · `scn` *dû* (`di + lu`), *â* (`a + la`), *ntô* (`nta + lu`) · `fro` *au* (`a + le`), *des* (`de + les`), *el* (`en + le`) · `frm` *du* (`de + le`), *au* (`a + le`), *ou* (`en + le`) · `pro` *del* (`de + lo`), *au* (`a + lo`) *(N/A in `ro`; 0 attested in `sc`)*
  2. **Verb (or auxiliary) + enclitic / mesoclitic pronouns (`VERB`/`AUX + PRON` [+ `PRON`])** *(Roberts, [Ch. 48 §48.2–§48.3](/oxford-romance/phenomena/03-pronouns-and-clitics); Poletto & Tortora, Ch. 47 §47.4.2; Dubert & Galves, [Ch. 23 §23.3.5.4, §23.4.7](/oxford-romance/languages/23-galician-portuguese))*:
     - *Examples:* `ca` *fer-ho* (`fer + ho`), *convertir-se* (`convertir + se`) · `es` *hacerlo* (`hacer + lo`), *convertirse* (`convertir + se`) · `gl` *termos* (`ter + me + os`), *pódese* (`pode + se`) · `it` *farlo* (`far + lo`), *dammelo* (`da + me + lo`), *andarsene* (`andare + se + ne`) · `pt` *pode-se* (`pode + se`), *fi-lo* (`fiz + o`), mesoclisis *contar-lhe-ei* (`contar + lhe + ei`) · `lij` *fâghe* (`fâ + ghe`), *dâse* (`dâ + se`), *anâsene* (`anâ + se + ne`) · `sc` *faendidda* (`faendi + dda`), *daemilu* (`dae + mi + lu`) · `scn` *Dimmi* (`di + mi`), *dimmillu* (`di + mi + lu`), *Datimi* (`Dati + mi`) · `pro` *fe-y* (`fe + y`), *fe-n* (`fe + n`) *(0 verb+clitic MWTs in `fr`, `oc`, `ro` [hyphen-attached without MWT], `fro`, `frm`)*
- **Motivated language-specific exceptions:**
  - **Romanian (`ro`)** has **0 `ADP+DET` MWTs** for typological reasons: its definite article is an enclitic affix on the noun/adjective (*drumul*, *băiatului*), and most prepositions block definite marking on unmodified nouns ([Ch. 8](/oxford-romance/languages/08-romanian); Giusti, Ch. 30 §30.3; Dragomirescu & Nicolae, Ch. 56 §56.2.1.3).
  - **Proclisis on infinitives** in `fr`, `BrPt`, and **Sardinian** (*pro la bier*, [Ch. 17 §17.4.3.1](/oxford-romance/languages/17-sardinian)) explains why `fr` has 0 verb+clitic MWTs and `sc-ContSar` has only 8 (restricted to gerunds and imperatives).
  - @NoteLudovica: Stale documentation contradicts UD v2.19 data in `it/tokenization.md` (claims no MWTs vs. 59,841 actual MWTs), `gl/tokenization.md` (claims no MWTs vs. 16,766 actual MWTs), and `fro/index.md` (claims contractions unsplit vs. 2,794 actual MWTs).


#### 2.4.1 Extended contractions beyond core `ADP+DET` and `VERB+PRON`

- Split productive morphosyntactic fusions; keep lexicalized words intact.
- **Productive / morphosyntactically transparent fusions → split via MWT:**
    - `ADP + PRON`: `fr` *auquel* (`à + lequel`), *duquel* (`de + lequel`) · `gl` *deles* (`de + eles`), *nel* (`en + el`) · `pt` *dele* (`de + ele`), *disso* (`de + isso`) · `scn` *pircui* (`pir + cui`) · `fro` *auquel* (`a + lequel`) · `frm` *desquieulx* (`de + lesquels`), *ausquelles* (`à + lesquelles`) · `pro` *dequeres* (`de + queres`), *auquoal* (`a + loquoal`) *(not attested in `ca`, `es`, `it`, `ro`, `lij`, `oc`, `sc`)*;
    - `ADP +` indefinite article / demonstrative (`ADP + DET`) *(Dubert & Galves, [Ch. 23 §23.3.3.1](/oxford-romance/languages/23-galician-portuguese))*: `gl` *daquel* (`de + aquel`), *nese* (`en + ese`) · `pt` *dum* (`de + um`), *num* (`em + um`), *deste* (`de + este`) · `scn` *ôn* (`a + nu`) · `fr`/`frm` *dudit* (`de + ledit`);
    - Fused bi-pronominal clitic clusters (`PRON + PRON`) *(Pescarini, [Ch. 45 §45.2.1, §45.4.3–§45.4.5](/oxford-romance/phenomena/03-pronouns-and-clitics); Alsina, [Ch. 21 §21.5.1](/oxford-romance/languages/21-catalan))*: `gl` *mas* (`me + as`) · `it` *glielo* (`glie + lo`), `it-Old` *sen* (`se + ne`) · `pt` *lho* (`lhe + o`) · `scn` *tâ* (`ti + la`), *mâ* (`mi + la`), *tû* (`ti + lu`) · `fro` *jel* (`je + le`) · `pro` *lo-n* (`lo + n`);
    - Presentative / adverb + enclitic pronoun (`ADV + PRON`): `it` *eccolo* (`ecco + lo`), *eccoci* (`ecco + ci`), *eccole* (`ecco + le`), `it-Old` *nol* (`non + lo`);
    - Language-specific productive cliticizations: `gl` cliticized second form of the article (`VERB+DET` *desenvolve-lo → desenvolver + o*, `DET+DET` *tódolos → todos + os*, *ámbolos → ambos + os* — Dubert & Galves, [Ch. 23 §23.3.3.1](/oxford-romance/languages/23-galician-portuguese); Roberts, [Ch. 48 §48.5](/oxford-romance/phenomena/03-pronouns-and-clitics), citing Uriagereka 1988, 1995a).
      - @NoteLudovica: what to do with euphonic "l"? *(In `gl` `desenvolve-lo → desenvolver + o` / `tódolos → todos + os` and `pt` `fi-lo → fiz + o`, `-l-` is the historical assimilated allomorph of `o` < *ILLUM* after `-r`/`-s` and is normalized to `o`/`os` inside the MWT. Checked across `gl`: 280 MWTs + 15 unsplit bugs in `gl-CTG`; 0 occurrences in `gl-TreeGal` and `gl-PUD`.)*
  - **Opaque or lexicalized formations → single token:**
    - Reinforced comitatives (`MECUM`/`TECUM`/`SECUM` reflexes — Cappellaro, Ch. 44 §44.3.4–§44.3.5; Pescarini, Ch. 45 §45.2.3; Dragomirescu & Nicolae, [Ch. 56 §56.2.2](/oxford-romance/phenomena/02-nominal-group-case-gender)) remain single pronominal words: `es` *conmigo*, `pt` *comigo*, `gl` *comigo* *(note: Sardinian `cun megus` is two space-separated tokens, not a single word; historical `it-Old` `meco = me + con`, `seco`, `teco` may be documented as a closed historical set)*;
    - Borderline lexicalized `ADP+ADV` / `ADP+ADP` / `ADV+PRON` forms require a closed per-language decision rather than ad-hoc splitting: `pt` *daí* (`de + aí` "hence/from there"), *daqui* (`de + aqui` "from here"), *donde* (`de + onde` "whence"), *dentre* (`de + entre` "from among") · `scn` *dunni* (`di + unni` "from where"), *'napocu* (`'na + pocu` "a little") · `fro` *sin* (`si + en` "and then/of it", kept single `ADV`) · `pro` *dequi* (`de + aqui`), *en-la* (`en + la`).
  - @NoteAudit: **Checks completed & tracked in [Treebank Issue Tracker](/incubator/treebank-issues):** (1) `pt-PetroGold` false MWTs (`nula → em + ula`, `delta → de + elta`) → **#4**; (2) `noutros` is split across 5 `pt` treebanks (`GSD` 68, `Bosque` 10, `Alienista` 1, `PortJur` 1 as `ADP+DET`/`PRON`; `CINTIL` 41 as `ADP+ADJ` — a UPOS clash on `outro`, plus 11 unsplit in `GSD`) → **#5**; (3) `gl` 2nd article form has 0 occurrences in `gl-TreeGal`/`gl-PUD` and 15 unsplit bugs in `gl-CTG` (`terémo-la`, `mostrámo-lo`, `tódo-los`, etc.) → **#2**.

---

### 2.5 Clean canonical subtoken forms inside MWTs

- **UD General baseline:** MWT subtokens represent clean syntactic words whose UPOS and forms follow general UD conventions.
- **No artificial/synthetic characters in MWT subtokens:** never insert characters that do not belong to the canonical word form:
    - @NoteLudovica: `pt-CINTIL` uses trailing underscores `do → de_ + o` and synthetic hyphens absent from surface orthography in `pro-CorAG` `deu → de- + -lo` — tracked in [Treebank Issue Tracker (#5, #12)](/incubator/treebank-issues).
    - *Clean target examples:* `ca` `del → de + el` · `es` `al → a + el` · `fr` `au → à + le` · `gl` `do → de + o` · `it` `dell' → di + l'` · `pt` `do → de + o`, `pode-se → pode + se` · `lij` `do → de + o` · `oc` `del → de + lo` · `sc` `muttimi → mutti + mi` · `scn` `dû → di + lu` · `fro` `au → a + le` · `frm` `du → de + le` · `pro` `del → de + lo` *(N/A in `ro`)*
- **Consistent `UPOS` inside MWTs:** subtokens must receive the same `UPOS` they would receive outside an MWT (e.g., clitic `se` = `PRON`, preposition `de`/`em`/`a` = `ADP`, indefinite article `um`/`uma` = `DET`; on the `PRON` vs. `ADV` boundary for locative/partitive pro-PP clitics `ci/vi/ne`, `y/en`, `hi/en`, `bi/nde/nci`, see Pescarini, [Ch. 45 §45.2.1](/oxford-romance/phenomena/03-pronouns-and-clitics); Benincà & Poletto 2005; Rigau 1982):
  - @NoteLudovica: All UPOS & corrupt-MWT bugs are now logged in [Treebank Issue Tracker](/incubator/treebank-issues): `pt-GSD` `VERB+PART` `se` (125, **#6**); `pt` indefinite `dum`/`num` tagged `ADP+NUM` instead of `ADP+DET` (62, **#6–#7, #9–#11**); `pt-Bosque`/`GSD`/`PetroGold` `SCONJ+DET` (121, **#4, #6–#7** — *bad because `de`/`em` in `dos estuários`, `do futebol`, and `do que` is a preposition `ADP` governing a noun/comparative, not a subordinating conjunction `SCONJ`*); locative/partitive clitics oscillating `PRON`/`ADV` (`it-Old` `sen` **#14**, `it-ISDT` `immettervi` **#15**, `sc-ContSar` `intrendinci` **#18**); and corrupt MWTs (`it-Old` `nei → il + in` **#14**, `it-KIParlaForest` `dal → il + traffico` **#16**, `pt-PetroGold` `Potiguar-Ceará` **#4**).


---

## 3. Literature & Typological Background

Key comparative references from *The Oxford Guide to the Romance Languages* (Ledgeway & Maiden 2016) and primary literature grounding the tokenization and MWT rules above:

- **Articles, articulated prepositions, partitives & cliticized articles:**
  - *Prenominal (`ILLE`/`IPSE`) vs. Romanian enclitic definite article:* Giusti ([Ch. 30 §30.3](/oxford-romance/phenomena/02-nominal-group-case-gender)); Dragomirescu & Nicolae (Ch. 56 §56.2.1.3; [Romanian, Ch. 8](/oxford-romance/languages/08-romanian)); [Sardinian, Ch. 17](/oxford-romance/languages/17-sardinian); [Catalan, Ch. 21](/oxford-romance/languages/21-catalan).
  - *Extended prepositional contractions & Galician "second form of the article" (`desenvolve-lo`, `tódolos`):* Dubert & Galves ([Ch. 23 §23.3.3.1](/oxford-romance/languages/23-galician-portuguese)); Roberts ([Ch. 48 §48.5](/oxford-romance/phenomena/03-pronouns-and-clitics), citing Uriagereka 1988, 1995a: *Comemo-lo caldo*).
  - *Partitive article (`de + article`):* Giusti ([Ch. 30 §30.3](/oxford-romance/phenomena/02-nominal-group-case-gender)); Smith ([Ch. 18 §18.4.2.1.3](/oxford-romance/languages/18-french)); [Northern Italian, Ch. 13 §13.3.5](/oxford-romance/languages/13-northern-italian); [Italian, Tuscan & Corsican, Ch. 14 §14.3.1.2](/oxford-romance/languages/14-italian-tuscan-corsican); [Occitan, Ch. 19](/oxford-romance/languages/19-occitan).
- **Pronominal clitics (prosody, enclisis/mesoclisis, affixal status, clusters, pro-PPs, comitatives & enclitic possessives):**
  - *Clitic prosody & syntax–prosody mismatch:* Pescarini ([Ch. 45 §45.3](/oxford-romance/phenomena/03-pronouns-and-clitics); Peperkamp 1995, 1996; Pescarini 2011, 2013); Alsina ([Ch. 21 §21.5.1](/oxford-romance/languages/21-catalan)) on Catalan affix-like clitics; [Romanian, Ch. 8 §8.4.4.2](/oxford-romance/languages/08-romanian) (Ch. 45 §45.3.2–§45.3.3).
  - *Typological distribution of enclisis, proclisis, mesoclisis & Tobler–Mussafia:* Roberts ([Ch. 48 §48.2–§48.3](/oxford-romance/phenomena/03-pronouns-and-clitics)); Poletto & Tortora (Ch. 47 §47.4.2); Dubert & Galves ([Ch. 23 §23.3.5.4, §23.4.7](/oxford-romance/languages/23-galician-portuguese)); [French, Ch. 18 §18.4.3.3.1](/oxford-romance/languages/18-french); [Sardinian, Ch. 17 §17.4.3.1](/oxford-romance/languages/17-sardinian).
  - *Opaque bi-pronominal clusters & locative/partitive pro-PPs (`PRON` vs. `ADV`):* Pescarini ([Ch. 45 §45.2.1, §45.4.3–§45.4.5](/oxford-romance/phenomena/03-pronouns-and-clitics)); Alsina ([Ch. 21 §21.5.1](/oxford-romance/languages/21-catalan)); Benincà & Poletto (2005); Rigau (1982).
  - *Comitatives (`MECUM`) & enclitic possessives (`sorema`, `maică-ta`):* Cappellaro (Ch. 44 §44.3.4–§44.3.5); Giusti (Ch. 30 §30.1.4); Pescarini (Ch. 45 §45.2.3); Dragomirescu & Nicolae ([Ch. 56 §56.2.2](/oxford-romance/phenomena/02-nominal-group-case-gender)); [Southern Italian, Ch. 16 §16.3.1.4](/oxford-romance/languages/16-southern-italian).
- **Compounding & the lexicalist principle:**
  - *Morphological status of Romance compounds (`[NN]`, `[NA]`, `[VN]`, `[N-P-N]`):* Forza & Scalise ([Ch. 29 §29.1–§29.3](/oxford-romance/phenomena/01-morphology-and-lexicon)); Rainer (Ch. 28 §28.2).

---

## 4. Discussion

Team discussion for open harmonization points is tracked in [GitHub Issue #3 ↗](https://github.com/ellepannitto/romance-annotation/issues/3).
