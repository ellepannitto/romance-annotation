# `advmod:obl` — Syntactic Relation Comparison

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

**Documented in 1/14 curated varieties**: [`fro`](/languages/fro/dep/advmod-obl)

No dedicated `dep/advmod-obl.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Old French** | `fro` | Tier 3 | contracted advmod and oblique nominal | 79 | 1 | [`fro/dep/advmod-obl`](/languages/fro/dep/advmod-obl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/advmod-obl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/advmod-obl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Old French (<code>fro</code>)</strong> — 77 words</summary>

*Shortdef: contracted advmod and oblique nominal* · [Open original page](/languages/fro/dep/advmod-obl)

In the current version of the Old French treebank, fused words have not been split the way they
should be in Universal Dependencies. One of the contraction types that occur in Old French is
an adverbial modifier with an oblique pronoun, e.g. _sin_ = _si + en_.
These contractions are are currently attached to the verb as `advmod:obl`.

```sdparse
En ipse verbe sin dimes
advmod:obl(dimes, sin)
```

</details>

</details>
