# `DET` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/DET.html)

## UD General Definition

**`DET`** — *determiner* ([UD General ↗](https://universaldependencies.org/u/pos/DET.html))

> Determiners are words that modify [nouns](NOUN) or noun phrases and
> express the reference of the noun phrase in context. That is, a
> determiner may indicate whether the noun is referring to a definite or
> indefinite element of a class, to a closer or more distant element, to
> an element belonging to a specified person or thing, to a particular
> number or quantity, etc.
>
> Determiners under this definition include both _articles_
> and _pro-adjectives (pronominal adjectives)_, which is a slightly broader
> sense than what is usually regarded as determiners in English.
> In particular, there is no general requirement that a nominal can be
> modified by at most one determiner, although some languages may show
> a strong tendency towards such a constraint.
> (For example, an English nominal usually allows only one `DET` modifier,
> but there are occasional cases of _addeterminers_, which appear outside
> the usual determiner, such as [en] _all_ in _<b>all</b> the children survived_.
> In such cases, both _all_ and _the_ are given the POS `DET`.)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q08-possessives-det">08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)</a></li></ul></div>

**Documented in 6/14 curated varieties**: [`es`](/languages/es/pos/DET), [`fr`](/languages/fr/pos/DET), [`it`](/languages/it/pos/DET), [`pt`](/languages/pt/pos/DET), [`lij`](/languages/lij/pos/DET), [`fro`](/languages/fro/pos/DET)

No dedicated `pos/DET.md` page in: `ca`, `gl`, `ro`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | determiner | 363 | 0 | [`es/pos/DET`](/languages/es/pos/DET) |
| **French** | `fr` | Tier 1 | determiner | 99 | 0 | [`fr/pos/DET`](/languages/fr/pos/DET) |
| **Italian** | `it` | Tier 1 | determiner | 262 | 0 | [`it/pos/DET`](/languages/it/pos/DET) |
| **Portuguese** | `pt` | Tier 1 | determiner | 150 | 0 | [`pt/pos/DET`](/languages/pt/pos/DET) |
| **Ligurian** | `lij` | Tier 2 | determiner | 223 | 1 | [`lij/pos/DET`](/languages/lij/pos/DET) |
| **Old French** | `fro` | Tier 3 | determiner | 158 | 0 | [`fro/pos/DET`](/languages/fro/pos/DET) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/DET.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/DET.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 355 words</summary>

*Shortdef: determiner* · [Open original page](/languages/es/pos/DET)

**Definition**
Determiners are words that express the reference of a noun phrase in context. They typically modify a noun and provide grammatical information such as definiteness, specificity, and quantity. In Spanish, determiners agree in gender and number with the noun they modify.

The DET tag is used for the following categories of determiners in Spanish:

* Articles: Definite _el_, _la_, _los_, _las_ "the" and indefinite articles _un_, _una_, _unos_, _unas_ "a, some".
* Demonstratives: _este_, _esta_ "this", _estos_, _estas_ "these", _ese_, _esa_ "that", _esos_, _esas_ "those", _aquel_, _aquella_ "that (far)", _aquellos_, _aquellas_ "those (far)".
* Possessives: _mi_, _mis_ "my", _tu_, _tus_ "your", _su_, _sus_ "his/her/its/your (formal)/their", _nuestro_, _nuestra_, _nuestros_, _nuestras_ "our", _vuestro_, _vuestra_, _vuestros_, _vuestras_ "your (informal plural)".
* Quantifiers: _todo_, _toda_, _todos_, _todas_ "all", _mucho_, _mucha_, _muchos_, _muchas_ "much/many", _poco_, _poca_, _pocos_, _pocas_ "little/few", _algún_, _alguna_, _algunos_, _algunas_ "some", _ningún_, _ninguna_ "none", _bastantes_ "enough, quite a few", _varios_, _varias_ "several".

Quantifiers can also be used as [`PRON`](https://universaldependencies.org/languages/es/pos/PRON), where they stand alone and do not modify a noun. For example, _todos_ can mean "all" when modifying a noun, but can also mean "everyone" when used as a pronoun.

In spoken Spanish, stressed possessive determiners can sometimes be placed after the noun they modify, especially in informal contexts or for emphasis. This word order is more common in certain regions and dialects. However, the stressed possessive determiner still agrees in gender and number with the noun.

**Examples:**

* _la casa mía_ "my house" instead of _mi casa_
* _la suegra suya_ "his/her mother-in-law" instead of _su suegra_

In addition to the previously mentioned determiners, stressed possessive determiners could also be included in the list of Spanish determiners classified under the DET tag. Stressed possessives are used for emphasis and agree in gender and number with the noun they modify in different contexts they are usually classifed as [`PRON`](https://universaldependencies.org/languages/es/pos/PRON)

Stressed Possessives: _mío_, _mía_, _míos_, _mías_, "mine", _tuyo_, _tuya_, _tuyos_, _tuyas_, "yours", _suyo_, _suya_, _suyos_, _suyas_, "his, hers, its, theirs", _nuestro_, _nuestra_, _nuestros_, _nuestras_, "ours", _vuestro_, _vuestra_, _vuestros_, _vuestras_, "yours"

**Examples:**

* Stressed possessive: _Esa bicicleta es mía_ "That bicycle is mine."

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 92 words</summary>

*Shortdef: determiner* · [Open original page](/languages/fr/pos/DET)

**Definition**
We follow the definition for `DET` proposed in the universal scheme.

**Examples**

- articles (a closed class indicating definiteness, specificity or givenness): _le, la, les_
- possessive determiners: _mon, ton, son, ma, ta, sa, mes, tes, ses, notre, votre, leur, nos, vos, leurs_
- demonstrative determiners: e.g., _ce, cet, cette_ as in _J'ai vu <b>ce</b> vélo hier._
- interrogative determiners: _quel, quelle_ as in _"<b>Quelle</b> couleur aimez-vous?"_
- relative determiners: _quel, quelle_ as in _"Je me demande <b>quelle</b> couleur vous aimez."_
- quantity/quantifier determiners: _aucun_

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 254 words</summary>

*Shortdef: determiner* · [Open original page](/languages/it/pos/DET)

**Definition**

Determiners are words that modify [nouns](NOUN) or noun phrases and
express the reference of the noun phrase in context. 
Like adjectives, Italian determiners typically agree with the noun they modify for gender and number, e.g. _questo libro_ “this book” (masculin singular), _i libri_ “the books” (masculin plural), _la carta_ “the paper” (feminine singular). 

In Italian, usually a nominal allows for one DET modifier only, with the following exceptions:

- predeterminers (or addeterminers), which are also tagged `DET`. For example:
_<b>Tutti</b> gli amici_ "<b>All</b> the friends".
- possessive adjectives, which following the UD guidelines are also tagged as `DET`. For example:
_Mio padre_ "my father", _la mia macchina_ lit. "the my car", _la figlia mia_ lit. "the daughter my" 

**Corresponding language-specific part-of-speech tags:**

RD:	Definite article

RI:	Indefinite article

DE: Exclamative determiner 

DI:	Indefinite determiner	 

DQ:	Interrogative determiner

DR:	Relative determiner

DD:	Demonstrative determiner

T:  Predeterminer

AP:	Possessive adjective


**Examples**

- definite articles: _il, lo, la, gli_ "the"
- indefinite articles: _un, uno, una_ "a, an"
- demonstrative determiners: _questo_ "this", e.g. _Ho visto <b>questa</b> macchina ieri._ "I saw <b>this</b> car yesterday"
- interrogative determiners: _quale_ "which", e.g. _<b>Quale</b> macchina ti piace?_ "<b>Which</b> car do you like?"
- relative determiners: _quale_ "which", e.g. _Mi chiedo <b>quale</b> macchina ti piace._ "I wonder <b>which</b> car you like"
- indefinite determiners: _ogni_ "any", _tutti_ "all", _alcuni_ "some", _nessuno, nessuna_ "no", e.g. _Non abbiamo <b>nessuna</b> macchina disponibile_ "We have <b>no</b> car available"
- exclamative determiners: _quale_ in _<b>Quale</b> disastro!_ "What a mess!"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 143 words</summary>

*Shortdef: determiner* · [Open original page](/languages/pt/pos/DET)

**Definition**
Determiners are words that modify nouns or noun phrases and express the reference of the noun phrase in context. That is, a determiner may indicate whether the noun is referring to a definite or indefinite element of a class, to a closer or more distant element, to an element belonging to a specified person or thing, to a particular number or quantity, etc.

In Portuguese corpora, numerals are not tagged as `DET`. In a noun phrase such as "os cinco mortos" (the five dead [people]), only "os" is tagged as `DET`.

**Examples**

- articles (a closed class indicating definiteness, specificity or givenness): _o, a, os, as_
- possessive determiners: _meu, teu, seu, minha, meus, dele, nosso_
- demonstrative determiners: _este, isto, esta, aquele,_
- interrogative determiners: _qual_
- relative determiners: _que_
- quantity/quantifier determiners: _nenhum_, _todos_.

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 215 words</summary>

*Shortdef: determiner* · [Open original page](/languages/lij/pos/DET)

**Definition**

Determiners typically modify a noun or noun phrase and help identify or quantify its referent. Ligurian determiners include articles, demonstrative, exclamative, interrogative, relative, indefinite, negative and total determiners, as well as attributive possessives.

Attributive possessives are tagged `DET`, as in _mæ moæ_ “my mother”; possessives used pronominally are tagged [`PRON`](https://universaldependencies.org/u/pos/PRON.html). Both receive `Poss=Yes`.

**Partitive articles**

The partitive articles _de_, _da_, _do_, _di_, and _d’_ are analysed as single `DET` words with lemma _do_. They receive `Definite=Ind|PronType=Art` and agree in [`Gender`](https://universaldependencies.org/u/feat/Gender.html) and [`Number`](https://universaldependencies.org/u/feat/Number.html) with the noun. Unlike preposition-article contractions, they are not split into separate syntactic words.

In _ghe saià di aggiutti_ “there will be some help”, _di_ is a partitive article:

```conllu
1	ghe	ghe	PRON	_	_	2	expl	_	Gloss=there
2	saià	ëse	VERB	_	_	0	root	_	Gloss=will-be
3	di	do	DET	_	Definite=Ind|Gender=Masc|Number=Plur|PronType=Art	4	det	_	Gloss=some
4	aggiutti	aggiutto	NOUN	_	_	2	nsubj	_	Gloss=help

```

The same surface forms receive different analyses in other contexts:

* the preposition _de_ “of, about” is [`ADP`](https://universaldependencies.org/u/pos/ADP.html), as in _parlâ de Zena_ “to talk about Genoa”;
* a preposition-article contraction is split into an `ADP` and a definite `DET`, as in _a pòrta do giardin_ “the garden gate”, where _do_ = _de_ + _o_.

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 151 words</summary>

*Shortdef: determiner* · [Open original page](/languages/fro/pos/DET)

**Definition**
Determiners are words that modify nouns or noun phrases and express the reference of the noun phrase in context. That is, a determiner may indicate whether the noun is referring to a definite or indefinite element of a class, to a closer or more distant element, to an element belonging to a specified person or thing, to a particular number or quantity, etc.

**Examples**
- articles (a closed class indicating definiteness, specificity or givenness): _le, la, les, li , une, un_
- possessive determiners: _mon, mes, ma, ses, son, sa, s', si, nostre, vostre, noz, lor_
- demonstrative determiners: e.g., _ceste, cest, cil, cel, cele, celui, cestui, ces, icil, icel_
- interrogative determiners: _quel, qel "En <b>qel</b> endroit sont il?"_
- relative determiners: _quel, qel, quele "Ne savons el <b>qel</b> voie tienge"_
- quantity/quantifier determiners: _tous, toutes, tot, autre, autres, cascun, maint, molt, tel_

</details>

</details>
