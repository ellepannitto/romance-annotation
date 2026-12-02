# `PUNCT` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/PUNCT.html)

## UD General Definition

**`PUNCT`** — *punctuation* ([UD General ↗](https://universaldependencies.org/u/pos/PUNCT.html))

> Punctuation marks are non-alphabetical characters and character groups
> used in many languages to delimit linguistic units in printed text.
>
> Punctuation is not taken to include logograms such as _$_, _%_, and
> _§_, which are instead tagged as `SYM`. (Hint: if it corresponds
> to a word that you pronounce, such as _dollar_ or _percent_,
> it is `SYM` and not `PUNCT`.)
>
> Spoken corpora contain symbols representing pauses, laughter and other
> sounds; we treat them as punctuation, too. In these cases it is even
> not required that all characters of the token are non-alphabetical.
> One can represent a pause using a special character such as _#_,
> or using some more descriptive coding such as _[:pause]_.

**Documented in 5/14 curated varieties**: [`ca`](/languages/ca/pos/PUNCT), [`es`](/languages/es/pos/PUNCT), [`fr`](/languages/fr/pos/PUNCT), [`it`](/languages/it/pos/PUNCT), [`pt`](/languages/pt/pos/PUNCT)

No dedicated `pos/PUNCT.md` page in: `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Catalan** | `ca` | Tier 1 | punctuation | 62 | 0 | [`ca/pos/PUNCT`](/languages/ca/pos/PUNCT) |
| **Spanish** | `es` | Tier 1 | punctuation | 147 | 0 | [`es/pos/PUNCT`](/languages/es/pos/PUNCT) |
| **French** | `fr` | Tier 1 | punctuation | 37 | 0 | [`fr/pos/PUNCT`](/languages/fr/pos/PUNCT) |
| **Italian** | `it` | Tier 1 | punctuation | 60 | 0 | [`it/pos/PUNCT`](/languages/it/pos/PUNCT) |
| **Portuguese** | `pt` | Tier 1 | punctuation | 71 | 0 | [`pt/pos/PUNCT`](/languages/pt/pos/PUNCT) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/PUNCT.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/PUNCT.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 55 words</summary>

*Shortdef: punctuation* · [Open original page](/languages/ca/pos/PUNCT)

**Definition**

Punctuation marks are non-alphabetical characters and character groups used in many languages to delimit linguistic units in printed text.

Punctuation is not taken to include logograms such as _$_, _%_, and _§_, which are instead tagged as [`SYM`](https://universaldependencies.org/u/pos/SYM.html).

**Examples**

- Period: _<b>.</b>_
- Comma: _<b>,</b>_
- Parentheses: _<b>()</b>_

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 140 words</summary>

*Shortdef: punctuation* · [Open original page](/languages/es/pos/PUNCT)

**Definition**

Punctuation marks are non-alphabetical characters and character groups used in many languages to delimit linguistic units in printed text.

Punctuation is not taken to include logograms such as _$_, _%_, and _§_, which are instead tagged as [`SYM`](https://universaldependencies.org/languages/es/pos/SYM).

**Examples**

- Period: _<b>.</b>_
- Comma: _<b>,</b>_
- Parentheses: _<b>()</b>_

In Spanish, the opening question mark (¿) and the opening exclamation mark (¡) are used at the beginning of a question
or an exclamatory statement and are always paired with their corresponding closing punctuation marks at the end (? and
! respectively).

For instance:

_¿Cómo estás?_ "How are you?"
_¡Qué sorpresa!_ "What a surprise!"

These punctuation marks are always used in standard written Spanish. In some informal settings like social media or
text messages, they might be omitted, but this is not considered grammatically correct.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 31 words</summary>

*Shortdef: punctuation* · [Open original page](/languages/fr/pos/PUNCT)

**Definition**

Punctuation marks are non-alphabetical characters and character groups used to delimit linguistic units in printed text.
They are tagged `PUNCT` regardless of their function.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 53 words</summary>

*Shortdef: punctuation* · [Open original page](/languages/it/pos/PUNCT)

**Definition**

Punctuation marks are non-alphabetical characters and character groups
used to delimit linguistic units in printed text.

Punctuation is not taken to include logograms such as _$_, _%_, and
_§_, which are instead tagged as [`SYM`](https://universaldependencies.org/languages/it/pos/SYM).

**Examples**

- Period: _<b>.</b>_
- Comma: _<b>,</b>_
- Parentheses: _<b>(</b>_, _<b>)</b>_

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 63 words</summary>

*Shortdef: punctuation* · [Open original page](/languages/pt/pos/PUNCT)

**Definition**

Punctuation marks are non-alphabetical characters and character groups
used in many languages to delimit linguistic units in printed text.

Punctuation is not taken to include logograms such as _$_, _%_, and
_§_, which are instead tagged as [`SYM`](https://universaldependencies.org/languages/pt/pos/SYM).

**Examples**

- Period: _<b>.</b>_
- Comma: _<b>,</b>_
- Parentheses: _<b>()</b>_
- Quotes: _<b>«, », "</b>_
 
**References**

- [Wikipedia](http://en.wikipedia.org/wiki/Punctuation)

</details>

</details>
