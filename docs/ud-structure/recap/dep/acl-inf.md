# `acl:inf` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/acl.html)

## UD General Definition

*Language-specific subtype of universal relation **`acl`** (clausal modifier of noun (adnominal clause)) — not defined as a separate universal page in UD General ([`acl` in UD General ↗](https://universaldependencies.org/u/dep/acl.html)).*

> `acl` stands for finite and non-finite clauses that modify a nominal.  The `acl` relation 
> contrasts with the `advcl` relation, which is used for adverbial clauses
> that modify a predicate. The head of the `acl` relation is the noun
> that is modified, and the dependent is the head of the clause that
> modifies the noun.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/08-complex-clauses?id=q14-xcomp-vs-advcl">14. Subordination: xcomp vs. advcl, advcl:pred, and acl:inf</a> <em>(2.3 Complex clauses)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`pt`](/languages/pt/dep/acl-inf)

No dedicated `dep/acl-inf.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Portuguese** | `pt` | Tier 1 | acl:inf | 49 | 1 | [`pt/dep/acl-inf`](/languages/pt/dep/acl-inf) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/acl-inf.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/acl-inf.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 43 words</summary>

*Shortdef: acl:inf* · [Open original page](/languages/pt/dep/acl-inf)

This relation is a language-specific subtype of `acl`. There are also
2 other language-specific subtypes of `acl`: `acl:part`, `acl:relcl`.

`acl:inf` stands for infinitive clauses that modify a nominal.

Example:

```sdparse
Não tenho nada a perder.
acl:inf(nada,perder)
```

</details>

</details>
