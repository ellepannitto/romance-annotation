# `csubj:relcl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/csubj.html)

## UD General Definition

*Language-specific subtype of universal relation **`csubj`** (clausal subject) — not defined as a separate universal page in UD General ([`csubj` in UD General ↗](https://universaldependencies.org/u/dep/csubj.html)).*

> A clausal subject is a clausal syntactic subject of a clause, i.e.,
> the subject is itself a clause. The governor of this relation might
> not always be a verb: when the verb is a copular verb, the root of the
> clause is the complement of the copular verb. The dependent is the main lexical verb or other 
> predicate of the subject clause.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/08-complex-clauses?id=q11-relative-clauses">11. Relative clauses (acl:relcl &amp; *:relcl extensions)</a> <em>(2.3 Complex clauses)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`it`](/languages/it/dep/csubj-relcl)

No dedicated `dep/csubj-relcl.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | double pronoun construction or free relative acting as subject | 61 | 1 | [`it/dep/csubj-relcl`](/languages/it/dep/csubj-relcl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/csubj-relcl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/csubj-relcl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 63 words</summary>

*Shortdef: double pronoun construction or free relative acting as subject* · [Open original page](/languages/it/dep/csubj-relcl)

This syntactic subrelation (also implemented for <code>ccomp</code> and <code>advcl</code>) is used to distinguish a so-called free relative clause from other occurrences of clauses acting as arguments in another matrix clause, according to its function.

```sdparse
Con lui se ne va chi da tal parte inganna ;
csubj:relcl(va, inganna)
```

</details>

</details>
