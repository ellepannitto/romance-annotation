# 1.1. Tokenization and word segmentation

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Basic principles · [UD General Guideline ↗](https://universaldependencies.org/u/overview/tokenization.html)
> **Empirical 51-treebank audit & issue draft:** [Open 1.1 Tokenization and word segmentation Empirical Audit →](/ud-structure/audits/01-tokenization) · [MWT Action Plan & Literature →](/ud-structure/audits/01-tokenization-mwt-plan)


<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section:<ul><li><a href="#/ud-structure/05-typos?id=q16-foreign-and-typos">16. Foreign expressions, typos &amp; spoken disfluencies</a> <em>(in 1.5 Typos &amp; errors)</em></li><li><a href="#/ud-structure/14-syntactic-relations?id=q18-regional-and-historical-extensions">18. Regional, historical &amp; morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)</a> <em>(in 3.4 Syntactic relations)</em></li></ul></div>


## 1. UD General Reference

> UD adopts a **lexicalist** notion of syntactic word distinct from orthographic tokens. Multi-word tokens (`i-j` lines in CoNLL-U) split clitics and morphophonological contractions (e.g. preposition + article fusions) into separate syntactic words; words with spaces are allowed only for closed classes such as formatted numbers.

Official UD page: [https://universaldependencies.org/u/overview/tokenization.html](https://universaldependencies.org/u/overview/tokenization.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 14/14 curated varieties** · Covered by all 14 curated varieties.

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Tokenization and Word Segmentation` | — | — | 166 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Tokenization and Word Segmentation` | — | — | 127 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Tokenization and Word Segmentation` | [`tokenization.md`](/languages/fr/tokenization) | — | 189 | [Docs](/languages/fr/) |
| ✓ **Galician** | `gl` | Tier 1 | `Tokenization and Word Segmentation` | [`tokenization.md`](/languages/gl/tokenization) | — | 148 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | `Tokenization and Word Segmentation` | [`tokenization.md`](/languages/it/tokenization) | — | 402 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | `Tokenization and Word Segmentation` | — | — | 149 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | `Tokenization and Word Segmentation` | — | — | 53 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | `Tokenisation and Word Segmentation` | — | — | 131 | [Docs](/languages/lij/) |
| ✓ **Occitan** | `oc` | Tier 2 | `Tokenization and Word Segmentation` | — | — | 52 | [Docs](/languages/oc/) |
| ✓ **Sardinian** | `sc` | Tier 2 | `Tokenization and Word Segmentation` | — | — | 111 | [Docs](/languages/sc/) |
| ✓ **Sicilian** | `scn` | Tier 2 | `Tokenization and Word Segmentation` | — | — | 206 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | `Sentence segmentation`, `Tokenization and Word Segmentation` | — | — | 195 | [Docs](/languages/fro/) |
| ✓ **Middle French** | `frm` | Tier 3 | `Tokenization and Word Segmentation` | — | — | 33 | [Docs](/languages/frm/) |
| ✓ **Old Occitan** | `pro` | Tier 3 | `Tokenization and Word Segmentation` | — | — | 40 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/01-tokenization.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/01-tokenization.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (14 languages · <span class="ud-note-tag">2 team notes</span>)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 177 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Catalan docs](/languages/ca/))

* In general, words are delimited by whitespace characters. Description of exceptions follows.
* According to typographical rules, many punctuation marks are attached to a neighboring word.
  We usually tokenize them as separate tokens (words)
  with the exception of abbreviations such as _etc._ “etc.” which are kept as one token with the period.
* There are two main classes of multi-word tokens:
  * Contractions of prepositions and definite articles.
    Example: _al = a + el_ “to the”, _del = de + el_ “of the”.
  * Certain verb forms (infinitives, imperatives, present participles) are writen together with
    object clitic pronouns, while with other verb forms the clitics are written as separate words.
    Examples: _convertir-se = convertir + se_ “to become” (lit. “to convert itself”), _fer-ho_ “to do it”.
    Since the verb-clitic combination is written with a hyphen in Catalan, it could be split during the low-level tokenization.
    However, we treat it as a multi-word token to emphasize parallelism with Spanish, where it is written as one word.

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 138 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Spanish docs](/languages/es/))

* In general, words are delimited by whitespace characters. Description of exceptions follows.
* According to typographical rules, many punctuation marks are attached to a neighboring word.
  We usually tokenize them as separate tokens (words)
  with the exception of abbreviations such as _etc._ “etc.” which are kept as one token with the period.
* There are two main classes of multi-word tokens:
  * Contractions of prepositions and definite articles.
    Example: _al = a + el_ “to the”, _del = de + el_ “of the”.
  * Certain verb forms (infinitives, imperatives, present participles) are writen together with
    object clitic pronouns, while with other verb forms the clitics are written as separate words.
    Examples: _convertirse = convertir + se_ “to become” (lit. “to convert itself”), _hacerlo_ “to do it”.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 206 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full French docs](/languages/fr/))

* In general, words are delimited by whitespace characters and punctuations are considered as separated words.
 * Only numbers can contain spaces (following the regexp `[0-9 ,]+`).
 * There are several closed classes of contractions that are treated as multi-word tokens and segmented to individual syntactic words.
For instance, *au* -> *à* + *le*, *auquel* -> *de* + *lequel*.
Note that *du* and *des* are ambiguous and can be split or not depending of their usage.

For more details, see [tokenization](/languages/fr/tokenization).

**Source: `tokenization.md`** ([open full French docs](/languages/fr/))

****
Tokenization

The French tokenization follows the universal guidelines: contractions are undone (e.g., *au* becomes two tokens *à* + *le*).
Otherwise the tokenization is based on white spaces and punctuations (except for symbols *-* and *'* which are not split when they are in a named entity and a single word (*Etats-Unis*, *sous-marin* or *aujourd'hui* are not split).

When the symbol *-* is used between two different syntactic unit, the *-* is kept with the second part (usually a pronoun). Ex: *vient-il* &rarr; *vient* + *-il*.
The quote symbol (*'*) is kept with the previous part. Ex: *l'école* &rarr; *l'* + *école* and *j'arrive* &rarr; *j'* + *arrive*.

</details>

<details>
<summary><strong>Galician (<code>gl</code>)</strong> — 170 words <span class="ud-note-tag">1 note</span></summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Galician docs](/languages/gl/))

* Words are generally delimited by whitespace or punctuation. Exceptions:
  * Few numerical expressions (e.g., telephone numbers) are treated as single words and may contain punctuation or whitespace: *687 614 874*.
  * URLs, email addresses and other related expressions are treated as single words and may contain punctuation: *manuelmaria@as-pg.com*.
  * Abbreviations are also treated as single words and may contain punctuation: *etc.*.
* Galician has two main types of multiword tokens:
  * Verb forms with enclitic pronouns are written together: *cómeos=come+os*, *dixérono=dixeron+o*.
  * Contractions of prepositions and determiners or pronouns: e.g., *ao=a+o*, *polo=por+o*, *co=con+o*, *daquel=de+aquel*, *nese=en+ese*. Other (less frequent) contractions include demonstratives and pronouns: e.g., *aqueloutros=aquel+outros*.
  * Note that some of the above mentioned contracted forms may be ambiguous with single tokens (e.g., *dese* can be a form of the verb *dar* of a contraction of *de+ese*).

**Source: `tokenization.md`** ([open full Galician docs](/languages/gl/))

****
Tokenization

The Galician UD treebank does not contain multiword tokens.

<div class="ud-author-note note-ludovica"><span class="ud-note-tag">@NoteLudovica</span> this contradicts the <a href="https://universaldependencies.org/gl/index.html" target="_blank" rel="noopener">index</a></div>

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 446 words <span class="ud-note-tag">1 note</span></summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Italian docs](/languages/it/))

* Words are delimited by whitespaces, with some exceptions reported below:
  * in Italian orthography, punctuation marks are usually attached to a neighboring word (typically the preceding one). They are tokenized as separate tokens with the only exception of abbreviations and numerical expressions (see below);
  * numerical expressions (including dates) are treated as single words and may contain punctuation: *1.1.1970*, or *1/1/1970*, *11:00*, *2,5%*, *2-3*;
  * abbreviations are treated as single words and may contain punctuation, both word-internal (e.g. *U.S.A.*) and word-final (*etc.*);
  * multi-word tokens are used for the following cases: 1) prepositions combined with the definite article, e.g. *nella* “in the” (feminine), *del* “of the” (masculine); 2) clitic pronouns (both accusative and dative) appear as enclitics attached to the verb when used in imperative or non-finite moods, e.g. *dammelo* “give-to me-it”, *fallo* “do-it”, *mangiandolo* “eating-it”, *leggerlo* “to read-it”.

**Source: `tokenization.md`** ([open full Italian docs](/languages/it/))

****
Tokenization

The tokenization in the Italian UD treebank is a straightforward segmentation based on whitespace and punctuation. The following special cases deserve to be mentioned:

* Abbreviations are treated as single words regardless of whether they contain dots or other punctuation symbols.
Examples: _etc._, _ecc._, _es._, _art._, _tel._, _U.S.A._, _a.C._, _S.O.S._, _L._, _sig._
* Numerical expressions: dots (separating thousands), commas (separating decimals) and colons, (separating hours from minutes, and minutes from seconds) are part of the same token.
Examples: _4.755.000_, _19,30_, _355.089,40_, _20:24:0_
* Urls: are rendered as a single token
* Proper names may contain a dash "-"
Examples: _C-212-300_, _E-commerce_, _D-day_, _Yamate-dōri_
* Punctuation: "..." is single token

**Multi-word tokens**

The Italian UD treebank does not contain multiword tokens.

<div class="ud-author-note note-ludovica"><span class="ud-note-tag">@NoteLudovica</span> Esempio di nota — questa frase in <code>tokenization.md</code> è obsoleta: in realtà <code>index.md</code> e tutti gli 11 treebank italiani in UD v2.19 usano i multi-word tokens (59.841 MWT).</div>

**Fused words**

According to the UD guidelines, the basic units of annotation are syntactic words (not phonological or orthographic words), therefore we systematically split off clitics and articulated prepositions. Examples follow:

* _specializzarsi_ = _specializzare si_ = "to specialize oneself"
* _andarsene_ = _andare se ne_ = "to go away"
* _mangiarlo_ = _mangiare lo_ = "to eat it"
* _mangiarselo_ = _mangiare se lo_ = "to eat it oneself"
* _della_ = _di_ _la_ = "of the"
* _all'_ = _a l'_ = "to the"
* _degli_ = _di gli_ = "of the"

****
Sentence splitting

Each sentence contains only one root.
Splitting is usually performed after an end-of-sentence dot or after a colon or semicolon when these punctuation marks separate unrelated subparts of a sentence. Items in a list may sometimes be rendered as separate sentences.

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 160 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Portuguese docs](/languages/pt/))

Words are generally delimited by whitespace or punctuation. No tokens in any of the UD Portuguese corpora currently contain whitespace. Most corpora do use multiword tokens, since contractions in Portuguese are ubiquitous, from verbs to prepositions. For example forms like `do` = `de`+`o` (of+the)  or `fi-lo` = `fiz`+`o` (did+it).

Units that are generally tokenized apart include:

  * Contractions of determiners/prepositions (pelo=por+o, dele=de+ele, em+o=no, ...)
  * Hyphenated words are under review, some are treated as one token (pré-histórico, sul-coreana,	wi-fi,... ) but we intend to split them. That is, compounds with hyphen should be annotated as MWT (multi-word tokens) and split into tokens without the hyphen. That is, `homen-aranha` becomes two tokens `homen` and `aranha`.
  * Mesoclisis (like `contar-lhe-ei` would be `contar`, `lhe` and `ei`) and enclisis (e.g. `sentem-se` becomes `sentem` and `se`).

Units that are not tokenized apart include:

  * Acronyms (STF, E.U.)
  * Abbreviations without spaces (e.g., i.e.)

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 64 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Romanian docs](/languages/ro/))

* In general, words are delimited by whitespace characters. Description of exceptions follows.
* According to typographical rules, many punctuation marks are attached to a neighboring word. We always tokenize them as separate tokens (words); that holds even for hyphenated words pronounced joining two syllables in a single one, such as  ne-am, v-ați.

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 142 words</summary>

**Source: `index.md` — Tokenisation and Word Segmentation** ([open full Ligurian docs](/languages/lij/))

* Whitespace normally delimits tokens, and punctuation is separated from neighbouring words.
* Ordinary apostrophe elisions are split, with the apostrophe kept on the elided form: _l’erbo_ “the tree” is _l’_ + _erbo_, and _unn’atra_ “another” is _unn’_ + _atra_. Abbreviations and lexical hyphenated compounds remain single tokens.
* Multiword tokens are used for contractions of prepositions and definite articles: _inta_ = _inte_ + _a_ “in the”, _pe-o_ = _pe_ + _o_ “for the”, and _scê_ = _sce_ + _e_ “on the” (note that in _in scê_, the preceding _in_ is a separate word and only _scê_ is a multiword token).
* Verbs with one or more enclitics are also multiword tokens: _fâlo_ = _fâ_ + _lo_ “to do it” and _anâsene_ = _anâ_ + _se_ + _ne_ “to go away”.

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 63 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Occitan docs](/languages/oc/))

Whitespace signals word boundaries in Occitan. Additionally, some prepositions form multiword tokens with the masculin and plural forms of the determinate article. These are segmented into their components according to the UD Tokenization guidelines. Examples include forms such as *dau* (*de* + *lo*), *als* (*a* + *los*), *pel* (*per* + *lo*), etc.

</details>

<details>
<summary><strong>Sardinian (<code>sc</code>)</strong> — 122 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Sardinian docs](/languages/sc/))

* Words are generally delimited by whitespaces or apostrophes.
* Punctuation marks are treated as single tokens, with the only exception of apostrophes, that are always attached to its neighboring word:
	* in case of elision, the apostrophe is attached at the end of the word with the elided vocal: *unu ecantu-> un'ecantu* ("a piece")
	* in case of apheresis, the apostrophe is attached at the beginning of the word that undergoes the apheresis: *de -> 'e* ("of"), *bidda -> 'idda* ("village")

* Multi-word tokens are only used for the cases of contractions between verbs and clitics: *daemilu -> dae + mi + lu* (lit "give + to me + it")

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 217 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Sicilian docs](/languages/scn/))

* Words are delimited by whitespace or apostrophes.
* Punctuation marks are treated as separate tokens, with some exceptions:
  * Apostrophes indicate elision, and are attached to the neighbouring word that underwent elision. This commonly occurs with determiners: *d'iddu, l'acqua*;
  * Apostrophes indicate apheresis, and are attached to the neighboring word that has undergone apheresis: *'na, 'nvitatu, 'nchianau, 'mmucciari*;
  * Apostrophes indicate apocope, and are attached to the nearby word that has undergone apocope: *cu', va', fa'*;
  * Numerical expressions are treated as single words and may contain punctuation: *'62, 150, 500*.
* Multi-word tokens are used for the following cases:
  * Articulated prepositions composed of a simple preposition and a definite article: *â* (a + la), *dû* (di + lu), *ô* (a + lu), *ntô* (nta + lu);
  * Articulated prepositions composed of a simple preposition and an indefinite article: *ôn* (a + nu);
  * Contraction of two clitic pronouns: *mâ* (mi + la), *mû* (mi + lu), *sû* (si + lu), *tû* (ti + lu);
  * Verbs containing one or more clitic pronouns: *dimmillu* (di + mi + lu), *riniscillu* (rinisci + lu);
  * Verbs containing personal pronouns as enclitic particles: *pinzàvatu* (pinzàva + tu);
  * Some compound forms: *’napocu* ('na + pocu).

---

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 217 words</summary>

**Source: `index.md` — Sentence segmentation** ([open full Old French docs](/languages/fro/))

Due to the natures of the original texts where sentence boundaries are not usually clearly marked by punctuation, we keep only one main clause per tree regardless of the punctuation added by modern transcriptions. See for instance in *La queste del saint Graal*, 

>  Certes, fet li rois, Keus, vos dites voir, ceste costume ai je toz jorz tenue et la tendrai tant com je porrai mes je avoie si grant joie de Lancelot et de ses cousins qui estoient venu a cort sain et haitié qu'il ne me sovenoit de la costume.

Is split in four trees:

- “Certes, fet li rois, Keus, vos dites voir”
- “ceste costume ai je toz jorz tenue”
- “et la tendrai tant com je porrai”
- “mes je avoie si grant joie de Lancelot et de ses cousins qui estoient venu a cort sain et haitié qu'il ne me sovenoit de la costume.”

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Old French docs](/languages/fro/))

* Words are delimited by whitespace or punctuation
* Contractions such as _sin_ = _si_ + _en_ are rendered as single words instead of multiword tokens, though this will probably change in the future. This is also reflected in their relation subtypes (see below).

</details>

<details>
<summary><strong>Middle French (<code>frm</code>)</strong> — 45 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Middle French docs](/languages/frm/))

Middle French tokenization is mostly based on whitespaces and punctuation.
Some work is still needed for a complete analysis of fused forms such as "dudit" = "de ledit" (ADP+DET) along the UD guidelines.

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 52 words</summary>

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Old Occitan docs](/languages/pro/))

White spaces in the editions of medieval texts are used as token delimiters. However, whenever a preposition and a determiner are contracted in one word, a multiword token is created.

For example: *del* (*de-* + *-lo*), *dels* (*de-* + *-los*).

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/01-tokenization.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/01-tokenization.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

<div class="ud-stats-wrap">
<table class="ud-stats-table ud-matrix-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Item</th>
<th class="col-notes">Notes</th>
<th class="lang-ud lang-sep">UD General</th>
<th class="lang-ca lang-sep">Catalan (<code>ca</code>)</th>
<th class="lang-es">Spanish (<code>es</code>)</th>
<th class="lang-fr">French (<code>fr</code>)</th>
<th class="lang-gl">Galician (<code>gl</code>)</th>
<th class="lang-it">Italian (<code>it</code>)</th>
<th class="lang-pt">Portuguese (<code>pt</code>)</th>
<th class="lang-ro">Romanian (<code>ro</code>)</th>
<th class="lang-lij">Ligurian (<code>lij</code>)</th>
<th class="lang-oc">Occitan (<code>oc</code>)</th>
<th class="lang-sc">Sardinian (<code>sc</code>)</th>
<th class="lang-scn">Sicilian (<code>scn</code>)</th>
<th class="lang-fro">Old French (<code>fro</code>)</th>
<th class="lang-frm">Middle French (<code>frm</code>)</th>
<th class="lang-pro">Old Occitan (<code>pro</code>)</th>
</tr>
</thead>
<tbody>
<tr>
<td class="col-feat">Preposition + article contractions (MWT)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Split via MWT (<code>ADP</code> + <code>DET</code>)</td>
<td class="lang-ca lang-sep">Split (<code>al</code>, <code>del</code>)</td>
<td class="lang-es">Split (<code>al</code>, <code>del</code>)</td>
<td class="lang-fr">Split (<code>au</code>, <code>aux</code>; <code>du</code>/<code>des</code> conditional)</td>
<td class="lang-gl">Split (<code>ao</code>, <code>polo</code>; flags ambiguous <code>dese</code>)</td>
<td class="lang-it">Split (<code>nella</code>, <code>del</code>, <code>all&#x27;</code>)</td>
<td class="lang-pt">Split (<code>do</code>, <code>no</code>)</td>
<td class="lang-ro">N/A (enclitic definite suffix on noun)</td>
<td class="lang-lij">Split (<code>inta</code>, <code>pe-o</code>, <code>scê</code>); partitives kept single <code>DET</code></td>
<td class="lang-oc">Split (<code>dau</code>, <code>als</code>, <code>pel</code>)</td>
<td class="lang-sc">Not used for ADP+DET (MWTs only verb+clitic)</td>
<td class="lang-scn">Split def &amp; indef (<code>â</code>, <code>dû</code>, <code>ôn</code>)</td>
<td class="lang-fro">Unsplit per docs (<code>sin</code>) + composite labels</td>
<td class="lang-frm">Unsettled (<code>dudit</code> flagged as TODO)</td>
<td class="lang-pro">Split (<code>del</code>, <code>dels</code>)</td>
</tr>
<tr>
<td class="col-feat">Verb + enclitic / mesoclitic pronouns (MWT)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Split clitics off host verb via MWT</td>
<td class="lang-ca lang-sep">Split hyphenated (<code>convertir-se</code>, <code>fer-ho</code>)</td>
<td class="lang-es">Split (<code>convertirse</code>, <code>hacerlo</code>)</td>
<td class="lang-fr">Preverbal clitics separate; inverted <code>-il</code> hyphenated</td>
<td class="lang-gl">Split attached enclitics (<code>cómeos</code>, <code>dixéronvolo</code>)</td>
<td class="lang-it">Split enclitics (<code>dammelo</code>, <code>leggerlo</code>)</td>
<td class="lang-pt">Split enclisis &amp; mesoclisis (<code>contar-lhe-ei</code>)</td>
<td class="lang-ro">Hyphenated clitics split at punctuation (<code>ne-am</code>)</td>
<td class="lang-lij">Split enclitics (<code>fâlo</code>, <code>anâsene</code>)</td>
<td class="lang-oc">Not detailed</td>
<td class="lang-sc">Split enclitics (<code>daemilu</code> = dae+mi+lu)</td>
<td class="lang-scn">Split verb+clitic (<code>dimmillu</code>), clitic+clitic (<code>mâ</code>), enclitic subj (<code>pinzàvatu</code>)</td>
<td class="lang-fro">Not detailed (contractions kept unsplit)</td>
<td class="lang-frm">Not detailed</td>
<td class="lang-pro">Not detailed (gap noted)</td>
</tr>
<tr>
<td class="col-feat">Apostrophes (elision / apheresis / apocope)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Language-specific; separate syntactic words</td>
<td class="lang-ca lang-sep">-</td>
<td class="lang-es">-</td>
<td class="lang-fr">Split (<code>l&#x27;</code>, <code>d&#x27;</code>, <code>qu&#x27;</code>)</td>
<td class="lang-gl">-</td>
<td class="lang-it">Split (<code>l&#x27;</code>, <code>dell&#x27;</code>)</td>
<td class="lang-pt">-</td>
<td class="lang-ro">-</td>
<td class="lang-lij">Split elision kept on elided form (<code>l&#x27;erbo</code> -&gt; <code>l&#x27;</code> + <code>erbo</code>)</td>
<td class="lang-oc">-</td>
<td class="lang-sc">Elision (<code>un&#x27;ecantu</code>) &amp; apheresis (<code>&#x27;e</code>, <code>&#x27;idda</code>) attached to affected word</td>
<td class="lang-scn">Elision (<code>l&#x27;acqua</code>), apheresis (<code>&#x27;na</code>), apocope (<code>va&#x27;</code>)</td>
<td class="lang-fro">-</td>
<td class="lang-frm">-</td>
<td class="lang-pro">-</td>
</tr>
<tr>
<td class="col-feat">Sentence segmentation policy</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Standard orthographic sentences</td>
<td class="lang-ca lang-sep">Standard</td>
<td class="lang-es">Standard</td>
<td class="lang-fr">Standard</td>
<td class="lang-gl">Standard</td>
<td class="lang-it">Dedicated <code># Sentence splitting</code> in <code>tokenization.md</code></td>
<td class="lang-pt">Standard</td>
<td class="lang-ro">Standard</td>
<td class="lang-lij">Standard</td>
<td class="lang-oc">Standard</td>
<td class="lang-sc">Standard</td>
<td class="lang-scn">Standard</td>
<td class="lang-fro">Custom: one main clause per tree regardless of editorial punctuation</td>
<td class="lang-frm">Standard</td>
<td class="lang-pro">Standard</td>
</tr>
<tr>
<td class="col-feat">Dedicated <code>tokenization.md</code> &amp; doc accuracy</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Dedicated <code>u/overview/tokenization.html</code></td>
<td class="lang-ca lang-sep">In <code>index.md</code> only</td>
<td class="lang-es">In <code>index.md</code> only</td>
<td class="lang-fr">Yes (<code>tokenization.md</code>)</td>
<td class="lang-gl">Stub (<code>tokenization.md</code>, 17 words)</td>
<td class="lang-it">Yes, but STALE claim &#x27;no MWTs at all&#x27; (contradicts v2.19 data)</td>
<td class="lang-pt">In <code>index.md</code> only</td>
<td class="lang-ro">In <code>index.md</code> only</td>
<td class="lang-lij">In <code>index.md</code> only</td>
<td class="lang-oc">In <code>index.md</code> only</td>
<td class="lang-sc">In <code>index.md</code> only</td>
<td class="lang-scn">In <code>index.md</code> only</td>
<td class="lang-fro">In <code>index.md</code> only</td>
<td class="lang-frm">In <code>index.md</code> only</td>
<td class="lang-pro">In <code>index.md</code> only</td>
</tr>
</tbody>
</table>
</div>
