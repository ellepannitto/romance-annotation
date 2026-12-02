# `Morph` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/index.html)

## UD General Definition

> *Language-specific feat page — **`Morph`** is not part of the universal UD inventory (see [UD General `feat` index ↗](https://universaldependencies.org/u/feat/index.html)).*

**Documented in 1/14 curated varieties**: [`fro`](/languages/fro/feat/Morph)

No dedicated `feat/Morph.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Old French** | `fro` | Tier 3 | verbal morphology of other parts of speech | 149 | 0 | [`fro/feat/Morph`](/languages/fro/feat/Morph) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Morph.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Morph.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Old French (<code>fro</code>)</strong> — 144 words</summary>

*Shortdef: verbal morphology of other parts of speech* · [Open original page](/languages/fro/feat/Morph)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#VFin">VFin</a></td>
  <td><a href="#VInf">VInf</a></td>
  <td><a href="#VPar">VPar</a></td>
</tr>
</table>

Normally, verbal forms (finite verbs, infinitives, and participles) are distinguished
using the [`VerbForm`](https://universaldependencies.org/u/feat/VerbForm.html) feature. This feature is used with verbs and auxiliary verbs
(all three forms), and also with nouns (infinitives and participles) and with adjectives
(participles only). However, other part-of-speech categories occasionally are derived
from verbal forms and retain their verbal morphological form (although frozen). These
have the form marked in the `Morph` feature.

**<a name="VFin">`VFin`</a>: finite verb**

**Examples**

* _Tut fol pur quei t' <b>esrages</b>_ ([`NOUN`](https://universaldependencies.org/languages/fro/pos/NOUN))

**<a name="VInf">`VInf`</a>: infinitive**

**Examples**

* _Icest lieu seintefied fud li bers Helchana <b>ácustumiers</b> á visiter pur Deu depreier oblatiuns faire é sacrifier..._ ([`ADJ`](https://universaldependencies.org/languages/fro/pos/ADJ))

**<a name="VPar">`VPar`</a>: participle**

**Examples**

* _Sovent vienent a parlement Et a celé et <b>voiant</b> gent_ ([`ADP`](https://universaldependencies.org/languages/fro/pos/ADP))

</details>

</details>
