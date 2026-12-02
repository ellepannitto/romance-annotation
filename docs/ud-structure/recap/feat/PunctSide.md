# `PunctSide` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/PunctSide.html)

## UD General Definition

**`PunctSide`** — *which side of paired punctuation is this?* ([UD General ↗](https://universaldependencies.org/u/feat/PunctSide.html))

> Distinguishes between initial and final form of pairwise punctuation
> (brackets, quotation marks, question and exclamation in Spanish). Note
> that "initial" and "final" are better terms than "left" and
> "right". The latter would be confusing in languages writing from right
> to left, like Arabic.

**Documented in 1/14 curated varieties**: [`es`](/languages/es/feat/PunctSide)

No dedicated `feat/PunctSide.md` page in: `ca`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | punctuation side | 150 | 0 | [`es/feat/PunctSide`](/languages/es/feat/PunctSide) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/PunctSide.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/PunctSide.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 142 words</summary>

*Shortdef: punctuation side* · [Open original page](/languages/es/feat/PunctSide)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Ini">Ini</a></td>
  <td><a href="#Fin">Fin</a></td>
</tr>
</table>

In Spanish, punctuation marks like question marks (¿?), exclamative marks (¡!), and quotation marks (“”) are used in pairs, with an opening mark at the beginning of the sentence or phrase and a closing mark at the end. This is different from English, where only the closing marks are used.

The two values for PunctSide in Spanish are:


**<a name="Ini">`Ini`</a>: initial**

Ini is used to indicate the opening punctuation mark in a sentence or phrase.

**Examples:**

* ¿ - ¿Cómo estás?
* ¡ - ¡Hola!
* “ - “Buenos días”


**<a name="Fin">`Fin`</a>: final**

Fin is used to indicate the closing punctuation mark in a sentence or phrase.

**Examples:**

* ? - ¿Cómo estás?
* ! - ¡Hola!
* ” - “Buenos días”

</details>

</details>
