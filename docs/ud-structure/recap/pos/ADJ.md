# `ADJ` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/ADJ.html)

## UD General Definition

**`ADJ`** — *adjective* ([UD General ↗](https://universaldependencies.org/u/pos/ADJ.html))

> Adjectives are words that typically modify nouns and specify their
> properties or attributes:
>
> _The **oldest French** bridge_
>
> They may also function as predicates, as in:
>
> _The car is **green**._
>
> Some words that could be seen as adjectives (and are tagged as such
> in other annotation schemes) have a different tag in UD: See `DET`
> for determiners and `NUM` for (cardinal) numbers.
>
> `ADJ` is also used for “proper adjectives” such as *European*
> (“proper” as in proper nouns, i.e., words that are derived from names
> but are adjectives rather than nouns).
>
> **Numbers vs. Adjectives:** In general, cardinal numbers receive the
> part of speech `NUM`, while _ordinal numbers_ (more
> precisely _adjectival_ ordinal numerals) receive the tag `ADJ`.
>
> There are words that may traditionally be called numerals in
> some languages (e.g., Czech) but which are treated as adjectives in our
> universal tagging scheme. In particular, the _adjectival_ ordinal numerals
> (note: Czech also has adverbial ones) behave both morphologically and syntactically as
> adjectives and are tagged `ADJ`.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q10-participles-and-gerunds">10. Participles &amp; gerunds (VERB vs. ADJ vs. NOUN)</a></li><li><a href="#/grew-results/q12-comparatives-and-degree">12. Comparative constructions (advcl:cmp &amp; Degree=Cmp|Sup|Abs)</a></li></ul></div>

**Documented in 6/14 curated varieties**: [`ca`](/languages/ca/pos/ADJ), [`es`](/languages/es/pos/ADJ), [`fr`](/languages/fr/pos/ADJ), [`it`](/languages/it/pos/ADJ), [`pt`](/languages/pt/pos/ADJ), [`fro`](/languages/fro/pos/ADJ)

No dedicated `pos/ADJ.md` page in: `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Catalan** | `ca` | Tier 1 | adjective | 178 | 0 | [`ca/pos/ADJ`](/languages/ca/pos/ADJ) |
| **Spanish** | `es` | Tier 1 | adjective | 278 | 0 | [`es/pos/ADJ`](/languages/es/pos/ADJ) |
| **French** | `fr` | Tier 1 | adjective | 53 | 0 | [`fr/pos/ADJ`](/languages/fr/pos/ADJ) |
| **Italian** | `it` | Tier 1 | adjective | 195 | 0 | [`it/pos/ADJ`](/languages/it/pos/ADJ) |
| **Portuguese** | `pt` | Tier 1 | adjective | 166 | 0 | [`pt/pos/ADJ`](/languages/pt/pos/ADJ) |
| **Old French** | `fro` | Tier 3 | adjective | 55 | 0 | [`fro/pos/ADJ`](/languages/fro/pos/ADJ) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/ADJ.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/ADJ.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 171 words</summary>

*Shortdef: adjective* · [Open original page](/languages/ca/pos/ADJ)

**Definition**

Adjectives are words that typically modify nouns and specify their properties or attributes. They may also function as predicates, as in

_El cotxe és <b>verd</b>._ "The car is green."

In Catalan, adjectives normally follow the noun, e.g. _La casa <b>groga</b>_ "The yellow house", although sometimes they may also precede the noun, e.g. _La <b>blanca</b> neu_ "The white snow".

Adjectives in Catalan agree in number and gender with the noun they modify, e.g. _la casa <b>groga</b>_ (femenine singular), _les cases <b>grogues</b>_ (femenine plural).

The class of adjectives in Catalan UD also includes _ordinal numbers_ and _participial adjectives_, both behaving as adjectives morphologically and syntactically. Note that _participles_ are word forms that may share properties and usage of adjectives and verbs. Depending on context, they may be classified as either [`VERB`](https://universaldependencies.org/u/pos/VERB.html) or ADJ.

To conform to the UD guidelines, possessive adjectives are handled as determiners [`DET`](https://universaldependencies.org/u/pos/DET.html).

**Examples**

* _gran_ "big"
* _vell_ "old"
* _verd_ "green"
* _incomprensible_ “incomprehensible”
* _primer_ "first", _segon_ "second", _tercer_ "third"

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 270 words</summary>

*Shortdef: adjective* · [Open original page](/languages/es/pos/ADJ)

**Definition**

Adjectives are words that typically modify nouns and specify their properties or attributes. They may also function as predicates, as in

_El coche es <b>verde</b>._ "The car is green."

In Spanish, adjectives normally follow the noun, e.g. _La casa <b>amarilla</b>_ "The yellow house", although sometimes they may also precede the noun, e.g. _La <b>blanca</b> nieve_ "The white snow".

Adjectives in Spanish agree in number and gender with the noun they modify, e.g. _la casa <b>amarilla</b>_ (femenine singular), _las casas <b>amarillas</b>_ (femenine plural).

**Examples**

* _grande_ "big"
* _viejo_ "old"
* _verde_ "green"
* _incomprensible_ “incomprehensible”
* _primero_ "first", _segundo_ "second", _tercero_ "third"

The class of adjectives in Spanish UD also includes ordinal numbers and participles. Ordinal numbers can function in different contexts, as adverbs (ADV) when modifying a verb (VERB), as adjectives (ADJ) when modifying a noun (NOUN). They are tagged `ADJ` in both situations (while the dependency relation will distinguish [`amod`](https://universaldependencies.org/languages/es/dep/amod) from [`advmod`](https://universaldependencies.org/languages/es/dep/advmod)). Note that participles are word forms that may share properties and usage of adjectives and verbs. Depending on context, they may be classified as either [`VERB`](https://universaldependencies.org/languages/es/pos/VERB) or ADJ. In the case of participial adjectives, the lemma is not the verb in the infinitive form, but rather the masculine singular form of the participle.

**For example:**

form: _moderada_; lemma: _moderado_ "moderated"
form: _organizadas_; lemma: _organizado_ "organized"

In Spanish, there are two types of possessive adjectives: unstressed (mi, tu, su, nuestro, vuestro) and stressed (mío, tuyo, suyo, nuestro, vuestro). These possessive adjectives agree in gender and number with the noun they modify and are treated as [`DET`](https://universaldependencies.org/languages/es/pos/DET) within the UD framework.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 46 words</summary>

*Shortdef: adjective* · [Open original page](/languages/fr/pos/ADJ)

**Definition**

Adjectives are words that typically modify nouns and specify their properties or attributes.
Adjectives in French agree in gender and number with the noun they modify (both in attributive and predicative position)

**Examples**

- _grand/grande/grands/grandes_ "big"
- _vieux/vieille/vieilles_ "old"

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 187 words</summary>

*Shortdef: adjective* · [Open original page](/languages/it/pos/ADJ)

**Definition**

Adjectives are words that typically modify nouns and specify their properties or attributes. In Italian, adjectives can be used predicatively (as in _La casa è gialla_ "The house is yellow") and attributively (as in _La casa gialla è a destra_ "The yellow house is on the right side").

Adjectives in Italian normally agree in number and gender with the noun they modify (both in attributive and predicative position), e.g. _la casa gialla_ (feminine singular), _le case gialle_ (feminine plural).

The class of adjectives in Italian UD also includes ordinal numbers and participial adjectives, both behaving as adjectives morphologically and syntactically.

To conform to the UD guidelines, possessive adjectives are handled as determiners [`DET`](https://universaldependencies.org/languages/it/pos/DET).


**Corresponding language-specific part-of-speech tags**

A:  Adjective

NO: Ordinal Number


**Examples**

* _grande_ "big"
* _vecchio_ "old"
* _verde_ "green"
* Un _caro_ amico "a dear friend"
* Un libro _interessante_ "An interesting book"
* Il cancello è _aperto_ "The gate is open"
* È stato _illuminante_ "It has been illuminating"
* _primo_ "first", _secondo_ "second", _terzo_ "third", _IV_ "fourth", _ennesimo_ "nth", _ultimo_ "last", _bis_ "bis", _ter_ "ter"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 93 words</summary>

*Shortdef: adjective* · [Open original page](/languages/pt/pos/ADJ)

**Definition**

Adjectives are words that typically modify nouns and specify their properties or attributes. They may also function as predicates, as in

_O carro é <b>verde</b>._ "The car is green."

Adjectives in Portuguese agree in number and gender with the noun they modify, e.g. _a casa <b>amarela</b>_ (femenine singular), _as casas <b>amarelas</b>_ (femenine plural).

To conform to the UD guidelines, possessive adjectives are handled as determiners [`DET`](https://universaldependencies.org/languages/pt/pos/DET).

**Examples**

* _grande_ "big"
* _velho_ "old"
* _verde_ "green"
* _incompreensível_ “incomprehensible”
* _primeiro_ "first", _segundo_ "second", _terceiro_ "third"

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 48 words</summary>

*Shortdef: adjective* · [Open original page](/languages/fro/pos/ADJ)

**Definition**

Adjectives are words that typically modify nouns and specify their properties or attributes.

Indefinites and adjectives are also annotated as `ADJ`.

Cardinal adjectives are annotated `NUM`.

**Examples**

- _grans/grande_
- _biax_ 
- _petis_
- _tel_
- _autre_
- _tox_
- _vostre_

</details>

</details>
