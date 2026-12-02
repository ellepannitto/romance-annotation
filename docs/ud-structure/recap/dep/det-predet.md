# `det:predet` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/det.html)

## UD General Definition

*Language-specific subtype of universal relation **`det`** (determiner) — not defined as a separate universal page in UD General ([`det` in UD General ↗](https://universaldependencies.org/u/dep/det.html)).*

> The relation determiner (`det`) holds between a nominal head and its
> [determiner](https://universaldependencies.org/u/pos/DET.html). Most commonly, a word of POS `DET` will have the relation `det` and vice versa. The known exceptions at present are:
>
> * In some of the datasets, a possessive determiner like [en] _my_ is currently given the POS tag `DET` but the relation `nmod`, so that it is parallel with other possessive constructions. This is not yet completely parallel across languages; in some languages, it is much more clear than in English how possessive determiners relate to adjectives, and the `nmod` relation is out of question.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q08-possessives-det">08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/det-predet), [`scn`](/languages/scn/dep/det-predet)

No dedicated `dep/det-predet.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | predeterminer | 75 | 2 | [`it/dep/det-predet`](/languages/it/dep/det-predet) |
| **Sicilian** | `scn` | Tier 2 | predeterminer | 60 | 1 | [`scn/dep/det-predet`](/languages/scn/dep/det-predet) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/det-predet.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/det-predet.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 68 words</summary>

*Shortdef: predeterminer* · [Open original page](/languages/it/dep/det-predet)

A predeterminer is the relation between the head of an NP and a word that precedes and modifies the meaning of the NP determiner. In Italian this relation is used for the lemmas *tutto*, *entrambi* and *ambedue* (all and both), when they appear in front of another determiner.

```sdparse
Tutte le persone 
det:predet(persone, Tutte)
```
```sdparse
Entrambi i satelliti 
det:predet(satelliti, Entrambi)
```

</details>

<details open>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 54 words</summary>

*Shortdef: predeterminer* · [Open original page](/languages/scn/dep/det-predet)

A predeterminer is the relation between the head of an NP and a word that precedes and modifies the meaning of the NP determiner. In Sicilian this relation is used for the lemma *tuttu*, when it appears in front of another determiner.

```sdparse
Tutti l'amici 
det:predet(amici, Tutti)
```

</details>

</details>
