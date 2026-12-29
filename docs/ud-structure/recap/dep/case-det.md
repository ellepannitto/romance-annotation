# `case:det` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/case.html)

## UD General Definition

*Language-specific subtype of universal relation **`case`** (case marking) — not defined as a separate universal page in UD General ([`case` in UD General ↗](https://universaldependencies.org/u/dep/case.html)).*

> The `case` relation is used for any case-marking element which is treated as a separate syntactic word (including prepositions, postpositions, and clitic case markers). Case-marking elements are treated as dependents of the noun they attach to or introduce. (Thus, contrary to SD, UD abandons treating a preposition as a mediator between a modified word and its object.) The `case` relation aims at providing a more uniform analysis of nominal elements, prepositions and case in morphologically rich languages: a nominal in an oblique case will receive the same dependency structure as a nominal introduced by an adposition.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/14-syntactic-relations?id=q18-regional-and-historical-extensions">18. Regional, historical &amp; morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)</a> <em>(3.4 Syntactic relations)</em></li></ul></div>

**Documented in 2/14 curated varieties**: [`fro`](/languages/fro/dep/case-det), [`frm`](/languages/frm/dep/case-det)

No dedicated `dep/case-det.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Old French** | `fro` | Tier 3 | preposition with determiner | 59 | 1 | [`fro/dep/case-det`](/languages/fro/dep/case-det) |
| **Middle French** | `frm` | Tier 3 | preposition with determiner | 29 | 1 | [`frm/dep/case-det`](/languages/frm/dep/case-det) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/case-det.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/case-det.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Old French (<code>fro</code>)</strong> — 55 words</summary>

*Shortdef: preposition with determiner* · [Open original page](/languages/fro/dep/case-det)

In the current version of the Maltese treebank, fused prepositions with determiners have not been split,
unlike in some other languages (e.g., Romance). They are tagged [`ADP`](https://universaldependencies.org/fro/pos/ADP) and attached as `case:det`.

```sdparse
Dan għamlu bil- ħabi . \n They did this by hiding .
case:det(ħabi, bil-)
```

</details>

<details open>
<summary><strong>Middle French (<code>frm</code>)</strong> — 25 words</summary>

*Shortdef: preposition with determiner* · [Open original page](/languages/frm/dep/case-det)

```sdparse
faictz du roy Loys unziesme , \n deeds of king Louis eleventh ,
case:det(roy, du) 
```

</details>

</details>
