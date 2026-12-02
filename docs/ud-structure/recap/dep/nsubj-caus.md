# `nsubj:caus` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/nsubj.html)

## UD General Definition

*Language-specific subtype of universal relation **`nsubj`** (nominal subject) — not defined as a separate universal page in UD General ([`nsubj` in UD General ↗](https://universaldependencies.org/u/dep/nsubj.html)).*

> A nominal subject (`nsubj`) is a nominal which is the syntactic subject and the proto-agent of a clause.
> That is, it is in the position that passes typical grammatical test for subjecthood, and this argument is the more agentive,
> the do-er, or the proto-agent of the clause. This nominal may be headed by a noun, 
> or it may be a pronoun or relative pronoun or, in ellipsis contexts, other things such as an adjective.
>
> **New from v2:** The `nsubj` relation is also used for the nominal subject of a passive verb or verb group, even
> though the subject is then not typically the proto-agent argument due to valency changing operations. For languages
> that have a grammaticalized passive transformation, it is strongly recommended to use the subtype `nsubj:pass` in 
> such cases. If the subject is of a copular clause whose predicate is itself a clause, `nsubj:outer` may be used.
>
> The governor of the `nsubj` relation might not always be a verb: when
> the verb is a copular verb, the root of the clause is the complement
> of the copular verb, which can be an adjective or noun, including a noun marked by a preposition,
> as in the examples below.

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/nsubj-caus)

No dedicated `dep/nsubj-caus.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | causative nominal subject | 104 | 1 | [`fr/dep/nsubj-caus`](/languages/fr/dep/nsubj-caus) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/nsubj-caus.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/nsubj-caus.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 100 words</summary>

*Shortdef: causative nominal subject* · [Open original page](/languages/fr/dep/nsubj-caus)

The `nsubj:caus` relation links the infinitive verb (i.e. the head of the sentence) to the syntactical subject of the sentence (i.e. the causer) in a causative construction.
The infinitive verb governs the causative verb with an [`aux:caus`](https://universaldependencies.org/languages/fr/dep/aux-caus) relation.
The true agent of the action described by the sentence is annotated with an [`iobj:agent`](https://universaldependencies.org/languages/fr/dep/iobj-agent), an [`obj:agent`](https://universaldependencies.org/languages/fr/dep/obj-agent) or an [`obl:agent`](https://universaldependencies.org/languages/fr/dep/obl-agent) relation.

```sdparse
Ses filles lui ont fait acheter un chiot. \n His girls made him buy a puppy.
aux:caus(acheter,fait)
nsubj:caus(acheter,filles)
iobj:agent(acheter,lui)
```

N.B.: For more details about the analysis of causatives see [this page](http://universaldependencies.org/fr/specific-syntax.html#causative).

</details>

</details>
