# `flat:redup` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/flat.html)

## UD General Definition

*Language-specific subtype of universal relation **`flat`** (flat expression) — not defined as a separate universal page in UD General ([`flat` in UD General ↗](https://universaldependencies.org/u/dep/flat.html)).*

> The `flat` relation is used to combine the elements of an expression where none of the immediate components can be identified as the sole head using standard substitution tests.
> This includes both cases where more than one component passes the head test – as in the name _<b>John Smith</b>_, where either _John_ or _Smith_ can replace the whole in most contexts – and cases where no component does – as in _<b>San Francisco</b>_ (in English).
> Note also that the `flat` relation is appropriate in such cases only when no more specific relation applies.
> For example, in coordination structures annotated with the `conj` relation, any of the conjuncts can usually replace the whole.

**Documented in 1/14 curated varieties**: [`it`](/languages/it/dep/flat-redup)

No dedicated `dep/flat-redup.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | reduplication | 35 | 1 | [`it/dep/flat-redup`](/languages/it/dep/flat-redup) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/flat-redup.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/flat-redup.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 29 words</summary>

*Shortdef: reduplication* · [Open original page](/languages/it/dep/flat-redup)

This relation is used generally for reduplicating constructions.

```sdparse
Ahi Pistoia , Pistoia , ché non stanzi d' incenerare ti
flat:redup(Pistoia, Pistoia)
```

</details>

</details>
