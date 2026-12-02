# `NUM` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/NUM.html)

## UD General Definition

**`NUM`** — *numeral* ([UD General ↗](https://universaldependencies.org/u/pos/NUM.html))

> A numeral is a word, functioning most typically as a determiner,
> adjective or pronoun, that expresses a number and a relation to the
> number, such as quantity, sequence, frequency or fraction.
>
> Note that cardinal numerals are covered by `NUM` whether they are used
> as determiners or not (as in _Windows <b>Seven</b>_) and whether they
> are expressed as words _(four)_, digits _(4)_ or Roman numerals
> _(IV)_. Other words functioning as determiners (including quantifiers
> such as _many_ and _few_) are tagged `DET`.
>
> Note that there are words that may be traditionally called numerals in
> some languages (e.g. Czech) but which are not tagged `NUM`. Such
> non-cardinal numerals belong to other parts of speech in our universal
> tagging scheme, based mainly on syntactic criteria: ordinal numerals
> are [adjectives](ADJ) _(first, second, third)_ or [adverbs](ADV) ([cs]
> _poprvé_ "for the first time"), multiplicative numerals are adverbs
> _(once, twice)_ etc.

**Documented in 5/14 curated varieties**: [`es`](/languages/es/pos/NUM), [`fr`](/languages/fr/pos/NUM), [`it`](/languages/it/pos/NUM), [`pt`](/languages/pt/pos/NUM), [`fro`](/languages/fro/pos/NUM)

No dedicated `pos/NUM.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | numeral | 220 | 0 | [`es/pos/NUM`](/languages/es/pos/NUM) |
| **French** | `fr` | Tier 1 | numeral | 81 | 0 | [`fr/pos/NUM`](/languages/fr/pos/NUM) |
| **Italian** | `it` | Tier 1 | numeral | 254 | 0 | [`it/pos/NUM`](/languages/it/pos/NUM) |
| **Portuguese** | `pt` | Tier 1 | numeral | 180 | 0 | [`pt/pos/NUM`](/languages/pt/pos/NUM) |
| **Old French** | `fro` | Tier 3 | numeral | 73 | 0 | [`fro/pos/NUM`](/languages/fro/pos/NUM) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/NUM.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/NUM.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 213 words</summary>

*Shortdef: numeral* · [Open original page](/languages/es/pos/NUM)

**Definition**

A numeral is a word, functioning most typically as a determiner, pronoun, adjective, or adverb, that expresses a number and a relation to the number, such as quantity, sequence, frequency, or fraction.

In Universal Dependencies, the NUM tag is reserved for definite cardinal numerals (e.g., _uno_ "one", _dos_ "two",
_tres_ "three") including fractions (e.g., _media_ "half", _tercio_ "third"). Ordinal numbers (e.g., _primero_ "first",
_segundo_ "second", _tercero_ "third") are tagged as adjectives or adverbs. When used as adjectives, they modify a noun
and agree with the noun in gender and number. When used as adverbs, they modify a verb, adjective, or other adverb, and
do not need to agree in gender or number. Multiplicative numerals (e.g., _doble_ "double", _triple_ "triple") are also
tagged as adjectives or adverbs, not as NUM.

Most cardinal numerals in Spanish do not agree with the counted noun in gender. The exception is the numeral _uno_
"one", which changes to "una" when modifying a feminine noun.

**Examples**

* Ordinal number as an adjective: _El primer día_ "The first day" (primer agrees with día in gender and number)
* Ordinal number as an adverb: _Llegó primero_ "He/She arrived first" (primero modifies the verb llegó and does not need to agree in gender or number)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 75 words</summary>

*Shortdef: numeral* · [Open original page](/languages/fr/pos/NUM)

**Definition**

A numeral is a word, functioning most typically as a determiner, a pronoun or an adjective, that expresses a number and a relation to the number, such as quantity, sequence, frequency or fraction.

Cardinal numerals are covered by `NUM` regardless of syntactic function and regardless of whether they are expressed as words (_quatre_ "four"), digits (4) or Roman numerals (IV). By contrast, ordinal numerals are always tagged `ADJ`.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 246 words</summary>

*Shortdef: numeral* · [Open original page](/languages/it/pos/NUM)

**Definition**

A numeral is a word, functioning most typically as a determiner,
adjective or pronoun, that expresses a number and a relation to the
number, such as quantity, sequence, frequency or fraction.

Cardinal numerals are covered by `NUM` whether they are used
as determiners or not (as in _Windows <b>Seven</b>_) and whether they
are expressed as words _(four)_, or digits _(4)_.

There are numerals belonging to other parts of speech in the universal
tagging scheme, based mainly on syntactic criteria: e.g. ordinal numerals
are tagged as [adjectives](ADJ) or [pronouns](PRON) _(first, second, third, ...)_. 
In Italian there are no adverbial numerals like [cs] _poprvé_ "for the first time" nor multiplicative numerals such as [en] _(once, twice)_.

Note that, since Roman numerals _(IV)_ are only used as ordinal numerals in Italian (Enciclopedia Treccani), they are tagged [`ADJ`](https://universaldependencies.org/languages/it/pos/ADJ) for coherence with other ordinal numerals. 
In this case we specify `NumType=Ord` as morphological feature. 
A similar treatment is reserved to a cardinal with a suffix such as *a*, *o*, *esimo*, *esima*, or the symbol *°* (similar to the English use of the suffix "th").

Other words functioning as determiners (including quantifiers such as _many_ and _few_) are tagged [`DET`](https://universaldependencies.org/languages/it/pos/DET).

**Examples**

Tagged as `NUM`:

- _0_, _1_, _2_, _2014_, _1000000_, _3,14159265359_
- _zero_, _uno_, _due_, _settantasette_

Tagged as [`ADJ`](https://universaldependencies.org/languages/it/pos/ADJ):

- _<b>XX</b> secolo_ 
- _48esimo_
- _primo_, _secondo_, _ultima_
- _20°_

Tagged as [`PRON`](https://universaldependencies.org/languages/it/pos/PRON):

- _il terzo ad arrivare_ "the third to arrive"

**References**

[Enciclopedia Treccani](http://www.treccani.it/enciclopedia/aggettivi-numerali-ordinali_%28La_grammatica_italiana%29/)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 173 words</summary>

*Shortdef: numeral* · [Open original page](/languages/pt/pos/NUM)

**Definition**

A numeral is a word, functioning most typically as a determiner,
adjective or pronoun, that expresses a number and a relation to the
number, such as quantity, sequence, frequency or fraction.

Note that cardinal numerals are covered by `NUM` whether they are used
as determiners or not (as in _Windows <b>Sete</b>_) and whether they
are expressed as words _(quatro)_, digits _(4)_ or Roman numerals
_(IV)_. Other words functioning as determiners (including quantifiers
such as _muito_ and _pouco_) are tagged [`DET`](https://universaldependencies.org/languages/pt/pos/DET).

Note that there are words that may be traditionally called numerals in
some languages (e.g. Czech and Portuguese) but which are not tagged `NUM`. 
Such non-cardinal numerals belong to other parts of speech in the universal
tagging scheme, based mainly on syntactic criteria. 
These are [adjectives](ADJ) _(primeiro, segundo, terceiro)_ (ordinal numerals) 
or [adverbs](ADV) (_mais_uma_vez_ "once more"; _pela_primeira_vez_ "for the first time").

**Examples**

- _0, 1, 2, 3, 4, 5, 2014, 1000000, 3.14159265359_
- _um, dois, três, trinta e sete_
- _I, II, III, IV, V, MMXIV_

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 67 words</summary>

*Shortdef: numeral* · [Open original page](/languages/fro/pos/NUM)

**Definition**

A numeral is a word, functioning most typically as a determiner, a pronoun or an adjective, that expresses a number and a relation to the number, such as quantity, sequence, frequency or fraction.

In the Old French treebank, `NUM` concerns cardinal `DET` only.

By contrast, ordinal numerals and cardinal adjectives are always tagged `ADJ`, and cardinal pronouns are tagged `PRON`.

</details>

</details>
