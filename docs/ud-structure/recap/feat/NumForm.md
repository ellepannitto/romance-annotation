# `NumForm` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/NumForm.html)

## UD General Definition

**`NumForm`** — *numeral form* ([UD General ↗](https://universaldependencies.org/u/feat/NumForm.html))

**Universal values:** `Combi`, `Digit`, `Roman`, `Word`

> Feature of cardinal and ordinal numbers. Is the number expressed by
> digits or as a word? This feature appears in a number of tagsets.
> Note that it is currently a bit Euro-centric because it distinguishes
> (Euro)Arabic digits and Roman numerals, but what
> about digits in various other scripts? In texts in many Indian scripts
> and in the Arabic script both native digits and Euro-Arabic digits can
> appear (e.g. 2014 vs. २०१४ in Devanagari).

**Documented in 1/14 curated varieties**: [`es`](/languages/es/feat/NumForm)

No dedicated `feat/NumForm.md` page in: `ca`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | numeral form | 112 | 0 | [`es/feat/NumForm`](/languages/es/feat/NumForm) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/NumForm.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/NumForm.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 102 words</summary>

*Shortdef: numeral form* · [Open original page](/languages/es/feat/NumForm)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Digit">Digit</a></td>
  <td><a href="#Roman">Roman</a></td>
  <td><a href="#Word">Word</a></td>
</tr>
</table>

`NumForm` is a lexical feature of [numerals](NUM) that marks whether the number is expressed by digits or letters.


**<a name="Word">`Word`</a>: number expressed in words**

**Examples**

* _uno_ "one"
* _diez_ "ten"
* _cien_ "one hundred"


**<a name="Digit">`Digit`</a>: number expressed using digits**

The Digit form is used when the numeral is expressed using digits (0-9).

**Examples**

* _1_ "one"
* _10_ "ten"
* _100_ "one hundred"


**<a name="Roman">`Roman`</a>: roman numeral**

**Examples**

* _I_ "one"
* _X_ "ten"
* _C_ "one hundred"

</details>

</details>
