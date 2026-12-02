# `NumType` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/NumType.html)

## UD General Definition

**`NumType`** — *numeral type* ([UD General ↗](https://universaldependencies.org/u/feat/NumType.html))

**Universal values:** `Card`, `Dist`, `Frac`, `Mult`, `Ord`, `Range`, `Sets`

> Some languages (especially Slavic) have a complex system of
> [numerals](https://universaldependencies.org/u/pos/NUM.html). For example, in the school grammar of Czech,
> the main part of speech is "numeral", it includes almost everything
> where counting is involved and there are various subtypes. It also
> includes interrogative, relative, indefinite and demonstrative words
> referring to numbers (words like _kolik / how many, tolik / so many,
> několik / some, a few),_ so at the same time we may have a non-empty
> value of `PronType`.  (In English, these words are called
> quantifiers and they are considered a subgroup of
> [determiners](https://universaldependencies.org/u/pos/DET.html).)
>
> From the syntactic point of view, some numtypes behave like adjectives
> and some behave like adverbs. We tag them `u-pos/ADJ` and
> `u-pos/ADV` respectively. Thus the `NumType` feature applies to
> several different parts of speech:
>
> * `u-pos/NUM`: cardinal numerals
> * `u-pos/DET`: quantifiers
> * `u-pos/ADJ`: definite adjectival, e.g. ordinal numerals
> * `u-pos/ADV`: adverbial (e.g. ordinal and multiplicative) numerals, both definite and pronominal

**Documented in 3/14 curated varieties**: [`es`](/languages/es/feat/NumType), [`fr`](/languages/fr/feat/NumType), [`it`](/languages/it/feat/NumType)

No dedicated `feat/NumType.md` page in: `ca`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | numeral type | 202 | 0 | [`es/feat/NumType`](/languages/es/feat/NumType) |
| **French** | `fr` | Tier 1 | numeral type | 103 | 0 | [`fr/feat/NumType`](/languages/fr/feat/NumType) |
| **Italian** | `it` | Tier 1 | numeral type | 155 | 0 | [`it/feat/NumType`](/languages/it/feat/NumType) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/NumType.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/NumType.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 192 words</summary>

*Shortdef: numeral type* · [Open original page](/languages/es/feat/NumType)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Card">Card</a></td>
  <td><a href="#Ord">Ord</a></td>
  <td><a href="#Frac">Frac</a></td>
</tr>
</table>

`NumType` is a lexical feature of [numerals](NUM) and some [adjectives](ADJ) in Spanish that denote counting by numbers.


**<a name="Card">`Card`</a>: cardinal number**

Cardinal numbers are numbers that denote quantity (one, two, three, etc.).

**Examples**

* _uno_ "one"
* _dos_ "two"
* _tres_ "three"


**<a name="Ord">`Ord`</a>: ordinal number**

Ordinal numbers are adjectives that denote the order of objects in a sequence. Some adjectives like "últimos" (last) and "primeros" (first) also receive this feature.

**Examples**

* _primero_ "first"
* _segundo_ "second"
* _tercero_ "third"


**<a name="Frac">`Frac`</a>: fraction**

Fractional numbers denote fractions. In the AnCora treebank, these are tagged as SYM (symbols).

**Examples**

* _1/2_ "one-half"
* _2/3_ "two-thirds"

Some determiners in Spanish also receive the NumType=Card feature, including "muchas" (many), "muchos" (many), "tantos" (so many), "demasiados" (too many), and "bastante" (enough). This is due to the fact that these determiners, similar to cardinal numbers, denote quantity. However, the application of the NumType=Card feature to these determiners is currently under review and may be subject to change in future revisions of the annotation guidelines.

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 95 words</summary>

*Shortdef: numeral type* · [Open original page](/languages/fr/feat/NumType)

In the three corpora **UD_French-ParTUT**, **UD_French-Sequoia** and **UD_French-GSD**, the feature `NumType` is used with values `Card` and `Ord`.

**<a name="Card">`Card`</a>: cardinal number or corresponding interrogative / relative / indefinite / demonstrative word**

Note that in some Indo-European languages there is a fuzzy borderline
between numerals and nouns for _thousand, million_ and _billion._

**Examples**

* _un, deux, trois_

**<a name="Ord">`Ord`</a>: ordinal number or corresponding interrogative / relative / indefinite / demonstrative word**

This is a subtype of adjective or (in some languages) of adverb.

**Examples**

* _premier, troisième, dernière_

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 143 words</summary>

*Shortdef: numeral type* · [Open original page](/languages/it/feat/NumType)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Card">Card</a></td>
  <td><a href="#Ord">Ord</a></td>
  <td><a href="#Range">Range</a></td>
  <td><a href="#Gen">Gen</a></td>
</tr>
</table>

The `NumType` feature applies to:

* `u-pos/NUM`: numerals
* `u-pos/ADJ`: adjectives, e.g. ordinal numerals

**<a name="Card">`Card`</a>: cardinal number or corresponding word**

**Examples**

* _uno_ "one", _due_ "two", _tre_ "three"

**<a name="Ord">`Ord`</a>: ordinal number or corresponding word**

This is a subtype of adjectives or pronouns.

**Examples**

* _primo_ "first", _secondo_ "second", _terzo_ "third";
* _III_, _IV_, _XIX_
* 30a, 30esima, 1°
* _bis_ "bis", _ter_ "ter", _quater_ "quater"

**<a name="Range">`Range`</a>: range of values**

**Examples**

Used for expressions such as:
* 2/3 Sett.
* 3/4 volte

**<a name="Gen">`Gen`</a>: generic numeral, i.e. a numeral that is neither of the above**

Currently not attested and also deprecated by v2 guidelines.

**Examples**

Used for time expressions such as:
* 23'
* 1'13''
* 1.00'16''

</details>

</details>
