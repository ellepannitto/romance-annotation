# `aux:caus` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/aux_.html)

## UD General Definition

*Language-specific subtype of universal relation **`aux`** (auxiliary) — not defined as a separate universal page in UD General ([`aux` in UD General ↗](https://universaldependencies.org/u/dep/aux_.html)).*

> An `aux` (auxiliary) of a clause is a function word associated with a verbal predicate that
> expresses categories such as tense, mood, aspect, voice or evidentiality. It is often a verb 
> (which may have non-auxiliary uses as well) but many languages have nonverbal TAME markers and these
> are also treated as instances of `aux`.
>
> **New from v2:** Auxiliaries used to construct the passive [voice](https://universaldependencies.org/u/feat/Voice.html) are now also labeled `aux`,
> although we strongly encourage the use of the subtype `aux:pass` in languages that have a grammaticalized (periphrastic)
> passive.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q04-aux-and-modals">04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) &amp; stale auxpass</a></li></ul></div>

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/aux-caus)

No dedicated `dep/aux-caus.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | causative auxiliary | 112 | 1 | [`fr/dep/aux-caus`](/languages/fr/dep/aux-caus) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/aux-caus.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/aux-caus.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 107 words</summary>

*Shortdef: causative auxiliary* · [Open original page](/languages/fr/dep/aux-caus)

The `aux:caus` relation is used to link the infinitive verb (i.e. the governor) and the causative verb in a causative construction.
In French, only the lemma _faire_ is used as a causative auxiliary.
The syntactical subject of the sentence (i.e. the causer) receives a [`nsubj:caus`](https://universaldependencies.org/languages/fr/dep/nsubj-caus) link.
The initial agent of the action described by the sentence is demoted and will either be annotated with an [`iobj:agent`](https://universaldependencies.org/languages/fr/dep/iobj-agent), an [`obj:agent`](https://universaldependencies.org/languages/fr/dep/obj-agent) or an [`obl:agent`](https://universaldependencies.org/languages/fr/dep/obl-agent) relation.

```sdparse
Marie a fait asseoir Pierre . \n Marie made Pierre sit.
aux:caus(asseoir,fait)
nsubj:caus(asseoir,Marie)
obj:agent(asseoir-4,Pierre-5)
```

N.B.: For more details about the analysis of causatives see [this page](http://universaldependencies.org/fr/specific-syntax.html#causative).

</details>

</details>
