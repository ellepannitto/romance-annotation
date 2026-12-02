# `dep:comp` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/dep.html)

## UD General Definition

*Language-specific subtype of universal relation **`dep`** (unspecified dependency) — not defined as a separate universal page in UD General ([`dep` in UD General ↗](https://universaldependencies.org/u/dep/dep.html)).*

> A dependency can be labeled as `dep` when it is impossible to determine a more precise relation.
> This may be because of a weird grammatical construction, or a limitation in conversion or parsing software.
> The use of `dep` should be avoided as much as possible.

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/dep-comp)

No dedicated `dep/dep-comp.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | unspecified dependency | 74 | 2 | [`fr/dep/dep-comp`](/languages/fr/dep/dep-comp) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/dep-comp.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/dep-comp.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 68 words</summary>

*Shortdef: unspecified dependency* · [Open original page](/languages/fr/dep/dep-comp)

The `dep:comp` relation is used in **UD_French-GSD** and in **UD_French-Spoken** for passive constructions (with the lemma *se* for the dependent).

```sdparse
Max s' intéressa à elle \n Max took interest in her
dep:comp(intéressa,s')
```

It is also used in construction *plus de*, *beaucoup de*:

```sdparse
le concept demande beaucoup de moyens \n the concept requires a lot of means
dep:comp(beaucoup,moyens)
```

</details>

</details>
