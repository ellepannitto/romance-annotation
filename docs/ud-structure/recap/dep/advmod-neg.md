# `advmod:neg` — Syntactic Relation Comparison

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

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/07-simple-clauses?id=q06-negation-polarity">06. Negation (Polarity=Neg, PronType=Neg, advmod:neg, French ne)</a> <em>(2.2 Simple clauses)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`it`](/languages/it/dep/advmod-neg)

No dedicated `dep/advmod-neg.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | negation word | 36 | 1 | [`it/dep/advmod-neg`](/languages/it/dep/advmod-neg) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/advmod-neg.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/advmod-neg.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 31 words</summary>

*Shortdef: negation word* · [Open original page](/languages/it/dep/advmod-neg)

The <code>advmod:neg</code> relation is used for adverbal negative modifiers.

```sdparse
Io non Enea , io non Paulo sono ;
advmod:neg(Enea, non)
advmod:neg(Paulo, non)
```

</details>

</details>
