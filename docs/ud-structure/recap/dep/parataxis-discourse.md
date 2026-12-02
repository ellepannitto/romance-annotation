# `parataxis:discourse` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/parataxis.html)

## UD General Definition

*Language-specific subtype of universal relation **`parataxis`** (parataxis) — not defined as a separate universal page in UD General ([`parataxis` in UD General ↗](https://universaldependencies.org/u/dep/parataxis.html)).*

> The parataxis relation (from Greek for "place side by side") is a
> relation between a word (often the main predicate of a sentence) and other
> elements, such as a sentential parenthetical or a clause after a “:” or
> a “;”, placed side by side without any explicit
> coordination, subordination, or argument relation with the head word. Parataxis is a discourse-like equivalent of coordination, and so usually obeys an iconic ordering. Hence it is normal for the first part of a sentence to be the head and the second part to be the parataxis dependent, regardless of the headedness properties of the language.  But things do get more complicated, such as cases of parentheticals, which appear medially.

**Documented in 1/14 curated varieties**: [`it`](/languages/it/dep/parataxis-discourse)

No dedicated `dep/parataxis-discourse.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | paratactic discourse | 39 | 1 | [`it/dep/parataxis-discourse`](/languages/it/dep/parataxis-discourse) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/parataxis-discourse.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/parataxis-discourse.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 34 words</summary>

*Shortdef: paratactic discourse* · [Open original page](/languages/it/dep/parataxis-discourse)

The specialization is used in the PoSTWITA, a tweet corpus, for semantically-void sentences used as discourse markers 

```sdparse
voglio dire , è sempre banale 
parataxis:discourse(banale, dire) 
```

</details>

</details>
