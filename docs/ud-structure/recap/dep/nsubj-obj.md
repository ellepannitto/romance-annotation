# `nsubj:obj` — Syntactic Relation Comparison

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

**Documented in 1/14 curated varieties**: [`fro`](/languages/fro/dep/nsubj-obj)

No dedicated `dep/nsubj-obj.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Old French** | `fro` | Tier 3 | fused subject and object pronoun | 96 | 1 | [`fro/dep/nsubj-obj`](/languages/fro/dep/nsubj-obj) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/nsubj-obj.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/nsubj-obj.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Old French (<code>fro</code>)</strong> — 94 words</summary>

*Shortdef: fused subject and object pronoun* · [Open original page](/languages/fro/dep/nsubj-obj)

In the current version of the Old French treebank, fused words have not been split the way they
should be in Universal Dependencies. One of the contraction types that occur in Old French is
a subject pronoun with an enclitic that represents the object pronoun. These fused pronouns are
currently attached to the verb as `nsubj:obj`.

Example: <!-- https://books.google.cz/books?id=BaFE2m2TgNgC&pg=PA12&lpg=PA12&dq=pronoun+jes+old+french&source=bl&ots=3QU_xuiRrd&sig=ACfU3U2Edh3zqSF7vZNVrNi1Ol8tZbeFMw&hl=cs&sa=X&ved=2ahUKEwig3oDX_qXwAhWJO-wKHaOqD34Q6AEwEXoECBYQAw#v=onepage&q=pronoun%20jes%20old%20french&f=false -->

_je les avrai &gt; <b>jes</b> avrai_ “I will have them”

```sdparse
jes avrai \n je les avrai
nsubj:obj(avrai-2, jes)
nsubj(avrai-6, je)
obj(avrai-6, les)
```

</details>

</details>
