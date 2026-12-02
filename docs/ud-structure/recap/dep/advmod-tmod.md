# `advmod:tmod` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/advmod.html)

## UD General Definition

*Language-specific subtype of universal relation **`advmod`** (adverbial modifier) — not defined as a separate universal page in UD General ([`advmod` in UD General ↗](https://universaldependencies.org/u/dep/advmod.html)).*

> An adverbial modifier of a word is a (non-clausal) [adverb](https://universaldependencies.org/u/pos/ADV.html)
> or adverbial phrase that serves to modify a predicate or a modifier word.
>
> In some situations in some languages, a limited set of adverbs can also
> modify nominals (e.g., _<b>only</b> on Monday_). The `advmod` relation or
> its subtype has to be used in such cases, too (see also `advmod:emph`).
>
>
> Note that in some grammatical traditions, the term _adverbial modifier_ covers
> constituents that function like adverbs regardless whether they are realized
> by adverbs, adpositional phrases, or nouns in particular morphological
> [cases](https://universaldependencies.org/u/feat/Case.html).
> We differentiate adverbials realized as adverbs _(advmod)_ and
> adverbials realized by noun phrases or adpositional phrases
> (`obl`). However, we do not differentiate between modifiers of predicates
> (adverbials in a narrow sense) and modifiers of other modifier words like
> adjectives or adverbs (sometime called qualifiers). These functions are all
> subsumed under `advmod`.

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/advmod-tmod), [`ro`](/languages/ro/dep/advmod-tmod)

No dedicated `dep/advmod-tmod.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | temporal adverbial modifier | 39 | 1 | [`it/dep/advmod-tmod`](/languages/it/dep/advmod-tmod) |
| **Romanian** | `ro` | Tier 1 | temporal adverbial modifier | 71 | 1 | [`ro/dep/advmod-tmod`](/languages/ro/dep/advmod-tmod) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/advmod-tmod.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/advmod-tmod.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 35 words</summary>

*Shortdef: temporal adverbial modifier* · [Open original page](/languages/it/dep/advmod-tmod)

This semantical subrelation is used to single out those adverbial modifiers that express a temporal reference.

```sdparse
andò vi poi lo Vas d' elezione 
advmod:tmod(andò, poi)
```

</details>

<details open>
<summary><strong>Romanian (<code>ro</code>)</strong> — 67 words</summary>

*Shortdef: temporal adverbial modifier* · [Open original page](/languages/ro/dep/advmod-tmod)

A temporal modifier is a subtype of the [`advmod`](https://universaldependencies.org/languages/ro/dep/advmod) relation: if the modifier is specifying a time, it is labeled as `tmod`.
This is parallel to [`obl:tmod`](https://universaldependencies.org/u/dep/obl.html), which covers temporal modifiers that are realized as nominals.

```sdparse
Puteți pe urmă să dormiți până poimâine dimineață .
advmod:tmod(dormiți, poimâine)
advmod:tmod(poimâine, dimineață)
```

“You can then sleep until the next morning.”

</details>

</details>
