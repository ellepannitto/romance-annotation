# `advcl:pred` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/advcl.html)

## UD General Definition

*Language-specific subtype of universal relation **`advcl`** (adverbial clause modifier) — not defined as a separate universal page in UD General ([`advcl` in UD General ↗](https://universaldependencies.org/u/dep/advcl.html)).*

> An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.),
> as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose
> clause, etc. The dependent must be clausal (or else it is an `advmod`) and the dependent is the main predicate of the clause.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/08-complex-clauses?id=q14-xcomp-vs-advcl">14. Subordination: xcomp vs. advcl, advcl:pred, and acl:inf</a> <em>(2.3 Complex clauses)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`it`](/languages/it/dep/advcl-pred)

No dedicated `dep/advcl-pred.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | adverbial secondary predication | 56 | 1 | [`it/dep/advcl-pred`](/languages/it/dep/advcl-pred) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/advcl-pred.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/advcl-pred.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 52 words</summary>

*Shortdef: adverbial secondary predication* · [Open original page](/languages/it/dep/advcl-pred)

The <code>pred</code> subrelation aims at unitarily representing the phenomenon of secondary predications (also “conjoined participles”, it. participio congiunto, “double nominative/accusative”, “subject/object complements”, “adverbial appositions”, “depictives”, and so on) in its different realisations.


```sdparse
L' altra è colei che s' ancise amorosa 
advcl:pred(ancise, amorosa)
```

</details>

</details>
