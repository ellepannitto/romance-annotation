# `expl:subj` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/expl.html)

## UD General Definition

*Language-specific subtype of universal relation **`expl`** (expletive) — not defined as a separate universal page in UD General ([`expl` in UD General ↗](https://universaldependencies.org/u/dep/expl.html)).*

> This relation captures expletive or pleonastic nominals. These are nominals that appear in an argument position of a predicate but which do not themselves satisfy any of the semantic roles of the predicate. The main predicate of the clause (the verb or predicate adjective or noun) is the governor. In English, this is the case for some uses of *it* and *there*: the existential *there*, and *it* when used in extraposition constructions.  (Note that both *it* and *there* also have non-expletive uses.)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/07-simple-clauses?id=q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a> <em>(2.2 Simple clauses)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/expl-subj)

No dedicated `dep/expl-subj.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | expletive | 68 | 2 | [`fr/dep/expl-subj`](/languages/fr/dep/expl-subj) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/expl-subj.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/expl-subj.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 61 words</summary>

*Shortdef: expletive* · [Open original page](/languages/fr/dep/expl-subj)

The `expl:subj` relation is used for expletive in a surface subject position.

It can be used in case of repeated subject in interrogatives:

```sdparse
Ces chiffres sont -ils élevés ? \n Are these numbers high?
expl:subj(sont,-ils)
```

And for other impersonal subjects:

```sdparse
Il existe des variantes dialectales \n There are dialectal variations
expl:subj(existe,il)
```

</details>

</details>
