# `dislocated:mod` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/dislocated.html)

## UD General Definition

*Language-specific subtype of universal relation **`dislocated`** (dislocated elements) — not defined as a separate universal page in UD General ([`dislocated` in UD General ↗](https://universaldependencies.org/u/dep/dislocated.html)).*

> The `dislocated` relation is used for fronted or postposed elements
> that do not fulfill the usual core grammatical relations of a
> sentence. These elements often appear to be in the periphery of the sentence, and may be separated off with a comma intonation.
>
> It is used for fronted elements that introduce the topic of a sentence, as in the following Japanese and Greek examples. The dislocated element attaches to the head of the clause to which it belongs:

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/dislocated-mod)

No dedicated `dep/dislocated-mod.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | dislocated modifier | 50 | 1 | [`fr/dep/dislocated-mod`](/languages/fr/dep/dislocated-mod) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/dislocated-mod.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/dislocated-mod.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 45 words</summary>

*Shortdef: dislocated modifier* · [Open original page](/languages/fr/dep/dislocated-mod)

The `dislocated:mod` relation is used between a dislocated modifier and its head. 

```sdparse
et puis les lycées , maintenant , les livres sont gratuits . \n And then the high schools, now, textbooks are free.
dislocated:mod(gratuits, lycées)
```

</details>

</details>
