# `advcl:tcl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/advcl.html)

## UD General Definition

*Language-specific subtype of universal relation **`advcl`** (adverbial clause modifier) — not defined as a separate universal page in UD General ([`advcl` in UD General ↗](https://universaldependencies.org/u/dep/advcl.html)).*

> An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.),
> as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose
> clause, etc. The dependent must be clausal (or else it is an `advmod`) and the dependent is the main predicate of the clause.

**Documented in 1/14 curated varieties**: [`ro`](/languages/ro/dep/advcl-tcl)

No dedicated `dep/advcl-tcl.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Romanian** | `ro` | Tier 1 | temporal adverbial clause | 80 | 1 | [`ro/dep/advcl-tcl`](/languages/ro/dep/advcl-tcl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/advcl-tcl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/advcl-tcl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Romanian (<code>ro</code>)</strong> — 76 words</summary>

*Shortdef: temporal adverbial clause* · [Open original page](/languages/ro/dep/advcl-tcl)

A temporal clause is a subtype of the [`advcl`](https://universaldependencies.org/languages/ro/dep/advcl) relation: if the subordinate clause is specifying a time, it is labeled as `tcl`.
This is parallel to [`obl:tmod`](https://universaldependencies.org/u/dep/obl.html), which covers temporal modifiers that are realized as nominals,
and [`advmod:tmod`](https://universaldependencies.org/languages/ro/dep/advmod-tmod), which covers temporal modifiers that are realized as adverbs.

```sdparse
De când am urcat , n-am mai coborât .
advcl:tcl(coborât, urcat)
```

“I haven't descended since I went up.”

</details>

</details>
