# `obj:obl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/obj.html)

## UD General Definition

*Language-specific subtype of universal relation **`obj`** (object) — not defined as a separate universal page in UD General ([`obj` in UD General ↗](https://universaldependencies.org/u/dep/obj.html)).*

> The object of a verb is the second most core argument of a verb after the subject.
> Typically, it is the noun phrase that denotes the entity acted upon or which undergoes a change of state or motion (the proto-patient).

**Documented in 1/14 curated varieties**: [`fro`](/languages/fro/dep/obj-obl)

No dedicated `dep/obj-obl.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Old French** | `fro` | Tier 3 | fused oblique and object pronoun | 113 | 1 | [`fro/dep/obj-obl`](/languages/fro/dep/obj-obl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/obj-obl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/obj-obl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Old French (<code>fro</code>)</strong> — 111 words</summary>

*Shortdef: fused oblique and object pronoun* · [Open original page](/languages/fro/dep/obj-obl)

In the current version of the Old French treebank, fused words have not been split the way they
should be in Universal Dependencies. One of the contraction types that occur in Old French is
an oblique dependent with an enclitic that represents the object pronoun. These contractions are
currently attached to the verb as `obj:obl`.

Example: <!-- https://books.google.cz/books?id=BaFE2m2TgNgC&pg=PA12&lpg=PA12&dq=pronoun+jes+old+french&source=bl&ots=3QU_xuiRrd&sig=ACfU3U2Edh3zqSF7vZNVrNi1Ol8tZbeFMw&hl=cs&sa=X&ved=2ahUKEwig3oDX_qXwAhWJO-wKHaOqD34Q6AEwEXoECBYQAw#v=onepage&q=pronoun%20jes%20old%20french&f=false -->

_Ço li deprient la sue pietét Que lur anseint ou le poissent recovrer &gt; Ço li deprient la sue pietét Que lur anseint <b>ol</b> poissent recovrer_

```sdparse
Ço li deprient la sue pietét Que lur anseint ol poissent recovrer
obj:obl(recovrer, ol)
```

</details>

</details>
