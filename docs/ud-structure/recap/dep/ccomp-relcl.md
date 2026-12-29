# `ccomp:relcl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/ccomp.html)

## UD General Definition

*Language-specific subtype of universal relation **`ccomp`** (clausal complement) — not defined as a separate universal page in UD General ([`ccomp` in UD General ↗](https://universaldependencies.org/u/dep/ccomp.html)).*

> A clausal complement of a verb or adjective is a dependent clause 
> which is a core argument. That is, it functions like an object of the verb, or
> adjective.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/08-complex-clauses?id=q11-relative-clauses">11. Relative clauses (acl:relcl &amp; *:relcl extensions)</a> <em>(2.3 Complex clauses)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`it`](/languages/it/dep/ccomp-relcl)

No dedicated `dep/ccomp-relcl.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | double pronoun construction or free relative acting as object | 74 | 1 | [`it/dep/ccomp-relcl`](/languages/it/dep/ccomp-relcl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/ccomp-relcl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/ccomp-relcl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 76 words</summary>

*Shortdef: double pronoun construction or free relative acting as object* · [Open original page](/languages/it/dep/ccomp-relcl)

This syntactic subrelation (also implemented for <code>csubj</code> and <code>advcl</code>) is used to distinguish a so-called free relative clause from other occurrences of clauses acting as arguments in another matrix clause, according to its function.

```sdparse
E già 'l maestro mio mi richiamava ; per ch' i' pregai lo spirto più avaccio che mi dicesse chi con lu' istava .
ccomp:relcl(dicesse, istava)
```

</details>

</details>
