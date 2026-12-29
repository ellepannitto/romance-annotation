<!-- Editable language-specific documentation texts for: 1.1. Tokenization and word segmentation -->
<!-- Add inline notes anywhere on their own line using: @NoteYourName: your comment -->
<!-- Example: @NoteLudovica: this section is useless because it's not language-specific -->

## Catalan (`ca`)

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

## Spanish (`es`)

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

## French (`fr`)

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

## Galician (`gl`)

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

@NoteLudovica: this contradicts the [index](https://universaldependencies.org/gl/index.html)

## Italian (`it`)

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

@NoteLudovica: Esempio di nota — questa frase in `tokenization.md` è obsoleta: in realtà `index.md` e tutti gli 11 treebank italiani in UD v2.19 usano i multi-word tokens (59.841 MWT).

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

## Portuguese (`pt`)

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Portuguese docs](/languages/pt/))

Words are generally delimited by whitespace or punctuation. No tokens in any of the UD Portuguese corpora currently contain whitespace. Most corpora do use multiword tokens, since contractions in Portuguese are ubiquitous, from verbs to prepositions. For example forms like `do` = `de`+`o` (of+the)  or `fi-lo` = `fiz`+`o` (did+it).

Units that are generally tokenized apart include:

  * Contractions of determiners/prepositions (pelo=por+o, dele=de+ele, em+o=no, ...)
  * Hyphenated words are under review, some are treated as one token (pré-histórico, sul-coreana,	wi-fi,... ) but we intend to split them. That is, compounds with hyphen should be annotated as MWT (multi-word tokens) and split into tokens without the hyphen. That is, `homen-aranha` becomes two tokens `homen` and `aranha`.
  * Mesoclisis (like `contar-lhe-ei` would be `contar`, `lhe` and `ei`) and enclisis (e.g. `sentem-se` becomes `sentem` and `se`).

Units that are not tokenized apart include:

  * Acronyms (STF, E.U.)
  * Abbreviations without spaces (e.g., i.e.)

## Romanian (`ro`)

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Romanian docs](/languages/ro/))

* In general, words are delimited by whitespace characters. Description of exceptions follows.
* According to typographical rules, many punctuation marks are attached to a neighboring word. We always tokenize them as separate tokens (words); that holds even for hyphenated words pronounced joining two syllables in a single one, such as  ne-am, v-ați.

## Ligurian (`lij`)

**Source: `index.md` — Tokenisation and Word Segmentation** ([open full Ligurian docs](/languages/lij/))

* Whitespace normally delimits tokens, and punctuation is separated from neighbouring words.
* Ordinary apostrophe elisions are split, with the apostrophe kept on the elided form: _l’erbo_ “the tree” is _l’_ + _erbo_, and _unn’atra_ “another” is _unn’_ + _atra_. Abbreviations and lexical hyphenated compounds remain single tokens.
* Multiword tokens are used for contractions of prepositions and definite articles: _inta_ = _inte_ + _a_ “in the”, _pe-o_ = _pe_ + _o_ “for the”, and _scê_ = _sce_ + _e_ “on the” (note that in _in scê_, the preceding _in_ is a separate word and only _scê_ is a multiword token).
* Verbs with one or more enclitics are also multiword tokens: _fâlo_ = _fâ_ + _lo_ “to do it” and _anâsene_ = _anâ_ + _se_ + _ne_ “to go away”.

## Occitan (`oc`)

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Occitan docs](/languages/oc/))

Whitespace signals word boundaries in Occitan. Additionally, some prepositions form multiword tokens with the masculin and plural forms of the determinate article. These are segmented into their components according to the UD Tokenization guidelines. Examples include forms such as *dau* (*de* + *lo*), *als* (*a* + *los*), *pel* (*per* + *lo*), etc.

## Sardinian (`sc`)

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Sardinian docs](/languages/sc/))

* Words are generally delimited by whitespaces or apostrophes.
* Punctuation marks are treated as single tokens, with the only exception of apostrophes, that are always attached to its neighboring word:
	* in case of elision, the apostrophe is attached at the end of the word with the elided vocal: *unu ecantu-> un'ecantu* ("a piece")
	* in case of apheresis, the apostrophe is attached at the beginning of the word that undergoes the apheresis: *de -> 'e* ("of"), *bidda -> 'idda* ("village")

* Multi-word tokens are only used for the cases of contractions between verbs and clitics: *daemilu -> dae + mi + lu* (lit "give + to me + it")

## Sicilian (`scn`)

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

## Old French (`fro`)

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

## Middle French (`frm`)

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Middle French docs](/languages/frm/))

Middle French tokenization is mostly based on whitespaces and punctuation.
Some work is still needed for a complete analysis of fused forms such as "dudit" = "de ledit" (ADP+DET) along the UD guidelines.

## Old Occitan (`pro`)

**Source: `index.md` — Tokenization and Word Segmentation** ([open full Old Occitan docs](/languages/pro/))

White spaces in the editions of medieval texts are used as token delimiters. However, whenever a preposition and a determiner are contracted in one word, a multiword token is created.

For example: *del* (*de-* + *-lo*), *dels* (*de-* + *-los*).
