# `PROPN` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/PROPN.html)

## UD General Definition

**`PROPN`** — *proper noun* ([UD General ↗](https://universaldependencies.org/u/pos/PROPN.html))

> A proper noun is a noun (or nominal content word) that is the name (or
> part of the name) of a specific individual, place, or object.
>
> Note that `PROPN` is only used for the subclass of nouns that are used
> as names and that often exhibit special syntactic properties (such as
> occurring without an article in the singular in English). When other
> phrases or sentences are used as names, the component words retain
> their original tags. For example, in _Cat on a Hot Tin Roof_, _Cat_ is
> `NOUN`, _on_ is `ADP`, _a_ is `DET`, etc.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q15-mwe-and-divergent-relations">15. MWEs &amp; inconsistently used relations (fixed, flat, compound, appos, list, dislocated)</a></li><li><a href="#/grew-results/q17-dom-and-nominal-case">17. Differential Object Marking (DOM) &amp; nominal Case</a></li></ul></div>

**Documented in 5/14 curated varieties**: [`es`](/languages/es/pos/PROPN), [`fr`](/languages/fr/pos/PROPN), [`it`](/languages/it/pos/PROPN), [`pt`](/languages/pt/pos/PROPN), [`fro`](/languages/fro/pos/PROPN)

No dedicated `pos/PROPN.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | proper_noun | 752 | 0 | [`es/pos/PROPN`](/languages/es/pos/PROPN) |
| **French** | `fr` | Tier 1 | proper noun | 66 | 0 | [`fr/pos/PROPN`](/languages/fr/pos/PROPN) |
| **Italian** | `it` | Tier 1 | proper noun | 81 | 0 | [`it/pos/PROPN`](/languages/it/pos/PROPN) |
| **Portuguese** | `pt` | Tier 1 | proper noun | 179 | 0 | [`pt/pos/PROPN`](/languages/pt/pos/PROPN) |
| **Old French** | `fro` | Tier 3 | proper noun | 49 | 0 | [`fro/pos/PROPN`](/languages/fro/pos/PROPN) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/PROPN.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/PROPN.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 739 words</summary>

*Shortdef: proper_noun* · [Open original page](/languages/es/pos/PROPN)

**Definition**

Proper nouns specifically represent the names of unique entities, such as individuals, organizations, or geographic
locations. Similar to common nouns, Spanish proper nouns also have grammatical features such as gender and number.
However, their gender and number are often inherent to the named entity and do not always follow the typical
masculine and feminine patterns seen in common nouns. Proper nouns do not usually require articles, but when they
do, the articles must agree with the proper noun's gender and number.

**Compound and simple proper nouns**

Names of entities often consist of multiple words. It is important to note that the UPOS tag `PROPN` always pertains
to a single word and is not automatically used for all words in a multiword name. A word may occur in a multiword
name while being a common [`NOUN`](https://universaldependencies.org/languages/es/pos/NOUN), an [`ADJ`](https://universaldependencies.org/languages/es/pos/ADJ), [`DET`](https://universaldependencies.org/languages/es/pos/DET), [`ADP`](https://universaldependencies.org/languages/es/pos/ADP) etc. The status of a multiword named entity can
be optionally indicated on a separate annotation layer but it is not the focus of morphosyntax. Therefore, we need
to formulate rules when we classify a word as `PROPN` by itself.

**Persons**

* Given name of a person is `PROPN` (_<b>Juan</b>, <b>María</b>, <b>William</b>_).
* Surname of a person is `PROPN` (_<b>Sánchez</b>, <b>Clinton</b>_), even if it is derived from a common noun or an adjective (_<b>Bueno</b>_).
* Spanish function words in Spanish personal names keep their original UPOS: in _<b>Miguel</b> de <b>Cervantes</b> y <b>Saavedra</b>_, _de_ is [`ADP`](https://universaldependencies.org/languages/es/pos/ADP) and _y_ is [`CCONJ`](https://universaldependencies.org/languages/es/pos/CCONJ).
  * Annotation of foreign function words in foreign personal names depends on how the corpus generally approaches annotation of [foreign material](https://universaldependencies.org/foreign.html).
* Similar approach applies to names of individual animals (not species), non-human characters in literature etc.

**Locations**

* Single-word names of cities, countries, mountains, rivers and other geographical features are `PROPN` regardless
  whether they are Spanish or foreign and whether they look like a Spanish common noun or adjective (_<b>Madrid</b>,
  <b>India</b>, <b>Huascarán</b>, <b>Cuenca</b>_).
* Spanish function words keep their original UPOS just like in personal names; for foreign function words it depends
  on the overall approach to foreign material. So, in _Los Ángeles_, the first word is [`DET`](https://universaldependencies.org/languages/es/pos/DET) (the name is Spanish,
  although the city now belongs to USA and is spelled without the accent in English); on the other hand, _de_ in
  _Rio de Janeiro_ does not have to be [`ADP`](https://universaldependencies.org/languages/es/pos/ADP), as the name is Portuguese.
* A combination of a Spanish adjective and common noun such as _Buenos Aires_ is annotated `ADJ NOUN`.
* If a multiword name of a natural feature contains a common noun that denotes the type of the feature, that common
  name is not `PROPN`. For example, in _Pico de <b>Teide</b>_, the UPOS tags are `NOUN` for _Pico_, `ADP` for _de_,
  and `PROPN` for _Teide_. Spanish adjectives keep the `ADJ` tag (as _Negro_ in _Río Negro_). On the other hand,
  similar words in foreign names will typically end up as `PROPN` in Spanish, especially if their meaning is not
  obvious to average Spanish speaker (for example, in _río <b>Sông Hương</b>_, the word _Sông_ is actually
  Vietnamese for “river”, but it is probably perceived just as a foreign name by most Spanish speakers).

**Organizations, products, book/movie/song titles etc.**

* Common Spanish words used as or in names of organizations and products keep their original (non-`PROPN`) UPOS tag.
  Treatment of non-Spanish words depends on the overall approach to foreign material in the corpus.
* Words created to name an organization or product are `PROPN` (e.g., _<b>Samsung</b>_).
* Multiword organization names may contain names of people or locations, then the above rules apply to such parts.

**Abbreviations**

* An abbreviation of a multiword name becomes `PROPN` (assuming it is a single token) even if the individual words
  would not be `PROPN` when the name is spelled out. For example, _<b>ONU</b>_ is `PROPN` but _Organización de las
  Naciones Unidas_ “United Nations” is `NOUN ADP DET NOUN ADJ`.


**Examples**

* _<b>Madrid</b>_ “Madrid”
* _<b>Antonio</b>_ “Antonio”


**Capitalization**

In Spanish, proper nouns are generally capitalized. This includes the first letter of the proper noun, as well as
any other words within a multi-word proper noun, such as place or organization names, with some exceptions like prepositions or articles:

* _<b>Río de la Plata</b>_ “La Plata River”
* _<b>Universidad de Salamanca</b>_ “University of Salamanca”

Note that when proper nouns are used in an adjectival form, they may lose their capitalization and be tagged as [`ADJ`](https://universaldependencies.org/languages/es/pos/ADJ)
as in _vino <b>francés</b>_ “French wine” (instead of "vino Francés")

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 60 words</summary>

*Shortdef: proper noun* · [Open original page](/languages/fr/pos/PROPN)

**Definition**

A proper noun is a noun (or nominal content word) that is the name (or part of the name) of a specific individual, place, or object.
The names of people living in a place (such as _Les Américains_ "The Americans") should be tagged as `NOUN`.

**Examples**

- _Pierre_
- _ONU_
- _Mexique_

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 74 words</summary>

*Shortdef: proper noun* · [Open original page](/languages/it/pos/PROPN)

**Definition**

A proper noun is a noun that is the name (or part of the name) of a unique entity, be it an individual, a place, or an object.

Acronyms of proper nouns, such as _UN_ and _NATO_, are also tagged as `PROPN`.

**Corresponding language-specific part-of-speech tags**

SP:	Proper noun

**Examples**

- _Maria_, _Michelangelo_
- _Londra_
- _Ansaldo Energia_
- _Kim Il Sung_
- _NATO_, _HBO_, _U.S.A._

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 173 words</summary>

*Shortdef: proper noun* · [Open original page](/languages/pt/pos/PROPN)

**Definition**

A proper noun is a noun (or nominal content word) that is the name (or
part of the name) of a specific individual, place, or object.

Note that `PROPN` is only used for the subclass of nouns that are used
as names and that often exhibit special syntactic properties. When other
phrases or sentences are used as names, the component words retain
their original tags. For example, in _Cat on a Hot Tin Roof_, _Cat_ is
[`NOUN`](https://universaldependencies.org/languages/pt/pos/NOUN), _on_ is [`ADP`](https://universaldependencies.org/languages/pt/pos/ADP), _a_ is [`DET`](https://universaldependencies.org/languages/pt/pos/DET), etc. 
However, for now, the Portuguese corpora are not very consistently annotated, as many proper nouns (that are  mwes)
are not split.


Acronyms of proper nouns, such as _EUA_ and _NATO_, should be tagged `PROPN`.
Even if they contain numbers (as in various product names), they are tagged `PROPN` and not [`SYM`](https://universaldependencies.org/languages/pt/pos/SYM):
_130XE_, _DC10_, _DC-10_.
However, if the token consists entirely of digits (like _7_ in _Windows 7_), it is tagged [`NUM`](https://universaldependencies.org/languages/pt/pos/NUM).

**Examples**

- _Maria_, _João_
- _Londres, Goiânia_
- _ONG_, _EUA_

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 43 words</summary>

*Shortdef: proper noun* · [Open original page](/languages/fro/pos/PROPN)

**Definition**

A proper noun is a noun (or nominal content word) that is the name (or part of the name) of a specific individual, place, or object.

**Examples**

- _Galaad_
- _Lancelot_
- _Arimacie_
- _Bretaigne_

</details>

</details>
