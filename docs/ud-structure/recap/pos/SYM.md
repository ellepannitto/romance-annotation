# `SYM` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/SYM.html)

## UD General Definition

**`SYM`** — *symbol* ([UD General ↗](https://universaldependencies.org/u/pos/SYM.html))

> A symbol is a word-like entity that differs from ordinary words by
> form, function, or both.
>
> Many symbols are or contain special non-alphanumeric characters,
> similarly to [punctuation](PUNCT).  What makes them different from
> punctuation is that they can be substituted by normal words.  This
> involves all currency symbols, e.g. _$ 75_ is identical to
> _seventy-five dollars_.
>
> Mathematical operators form another group of symbols.
>
> Another group of symbols is emoticons and emoji.
>
> Strings that consists entirely of alphanumeric characters are not
> symbols but they may be [proper nouns](PROPN): _130XE_, _DC10_; others
> may be tagged `PROPN` (rather than `SYM`) even if they contain special
> characters: _DC-10_. Similarly, abbreviations for single words are not symbols but are assigned the part of speech of the full form. For example, _Mr._ (mister), _kg_ (kilogram), _km_ (kilometer), _Dr_ (Doctor) should be tagged [nouns](NOUN). Acronyms for proper names such as _UN_ and _NATO_ should be tagged as [proper nouns](PROPN).
>
> Characters used as bullets in itemized lists _(•, ‣)_ are not symbols,
> they are punctuation.

**Documented in 4/14 curated varieties**: [`es`](/languages/es/pos/SYM), [`fr`](/languages/fr/pos/SYM), [`it`](/languages/it/pos/SYM), [`pt`](/languages/pt/pos/SYM)

No dedicated `pos/SYM.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | symbol | 128 | 0 | [`es/pos/SYM`](/languages/es/pos/SYM) |
| **French** | `fr` | Tier 1 | symbol | 52 | 0 | [`fr/pos/SYM`](/languages/fr/pos/SYM) |
| **Italian** | `it` | Tier 1 | symbol | 160 | 0 | [`it/pos/SYM`](/languages/it/pos/SYM) |
| **Portuguese** | `pt` | Tier 1 | symbol | 204 | 0 | [`pt/pos/SYM`](/languages/pt/pos/SYM) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/SYM.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/SYM.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 122 words</summary>

*Shortdef: symbol* · [Open original page](/languages/es/pos/SYM)

**Definition**

A symbol is a word-like entity that differs from ordinary words by form, function, or both. Symbols are distinct from [punctuation](PUNCT) that delimit linguistic units in printed text and do not have any semantic function. What makes them different from punctuation is that they can be substituted by normal words, as in currency symbols (e.g. _<b>$</b>_) and mathematical operators (e.g. _<b>+</b>_). Symbols also include emoticons and emoji, URL and e-mail addresses, hasthags and similar.

Abbreviations for single words are not symbols but are assigned the part of speech of the full form (e.g. NOUN for _dr._). Similarly, acronyms for proper nouns (e.g. _NATO_) or common nouns (e.g. _USB_) are annotated as PROPN and NOUN, respectively.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 45 words</summary>

*Shortdef: symbol* · [Open original page](/languages/fr/pos/SYM)

**Definition**

A symbol is a word-like entity that differs from ordinary words by form, function, or both.

**Examples**

- _$, %, §, ©_
- _+, −, ×, ÷, =, <, >_
- :), ♥‿♥, 😝
- _john.doe@universal.org, http://universaldependencies.org/, 1-800-COMPANY_

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 152 words</summary>

*Shortdef: symbol* · [Open original page](/languages/it/pos/SYM)

**Definition**

A symbol is a word-like entity that differs from ordinary words by form, function, or both.

We recognize as symbols:

* currency symbols: _$_
* mathematical operators:  _µg <b>/</b> m3_
* '/' used a separator: _2001 <b>/</b> 923 <b>/</b> CE_
* emoticons and emojis: :-)
* URLs and emails
* hashtags: _#_
* at-mentions: _@_

The following are not symbols:

* Proper nouns with numbers and special characters: _130XE_, _DC10_,  _DC-10_ are tagged [`PROPN`](https://universaldependencies.org/languages/it/pos/PROPN).
* Acronyms for proper nouns:  _UN_, _NATO_ are tagged as [`PROPN`](https://universaldependencies.org/languages/it/pos/PROPN).
* Abbreviated words: _Sig._ (signore), _kg_ (chilogrammo), _km_ (chilometro), _dott_ (dottore) are tagged [`NOUN`](https://universaldependencies.org/languages/it/pos/NOUN). 
* Characters used as bullets in itemized lists _(*, •, ‣)_ are [`PUNCT`](https://universaldependencies.org/languages/it/pos/PUNCT).

**Corresponding language-specific part-of-speech tags**

SYM: Symbol

X: Other


**Examples**

* _$, %, §, ©_
* _+, −, ×, ÷, =, <, >_
* :), ♥‿♥, 😝
* _john.doe@universal.org, http://universaldependencies.org/_
* _#universaldependencies_
* _@johndoe_

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 197 words</summary>

*Shortdef: symbol* · [Open original page](/languages/pt/pos/SYM)

**Definition**

A symbol is a word-like entity that differs from ordinary words by
form, function, or both.

Many symbols are or contain special non-alphanumeric characters,
similarly to [punctuation](PUNCT).  What makes them different from
punctuation is that they can be substituted by normal words.  This
involves all currency symbols, e.g. _$ 75_ is identical to
_seventy-five dollars_.

Mathematical operators form another group of symbols.

Another group of symbols is emoticons and emoji.

Strings that consists entirely of alphanumeric characters are not
symbols but they may be [proper nouns](PROPN): _130XE_, _DC10_; others
may be tagged `PROPN` (rather than `SYM`) even if they contain special
characters: _DC-10_. Similarly, abbreviations for single words are not
symbols but are assigned the part of speech of the full form. For
example, _Sr._ (senhor), _kg_ (kilograma), _km_ (quilômetro), _Dr_
(doutor) should be tagged [nouns](NOUN). Acronyms for proper names
such as _PT_ and _IBM_ should be tagged as [proper nouns](PROPN).

Characters used as bullets in itemized lists _(•, ‣)_ and parentheses
are not symbols, they are punctuation.

**Examples**

- _$_, _%_, _§_, _©_
- _+_, _−_, _×_, _÷_, _=_, _<_, _>_
- _:)_, _♥‿♥_, 😝
- _john.doe@universal.org_, _http://universaldependencies.org/_,
  _1-800-COMPANY_

</details>

</details>
