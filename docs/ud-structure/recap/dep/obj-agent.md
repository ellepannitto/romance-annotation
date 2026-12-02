# `obj:agent` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/obj.html)

## UD General Definition

*Language-specific subtype of universal relation **`obj`** (object) — not defined as a separate universal page in UD General ([`obj` in UD General ↗](https://universaldependencies.org/u/dep/obj.html)).*

> The object of a verb is the second most core argument of a verb after the subject.
> Typically, it is the noun phrase that denotes the entity acted upon or which undergoes a change of state or motion (the proto-patient).

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/obj-agent)

No dedicated `dep/obj-agent.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | agentive object | 202 | 2 | [`fr/dep/obj-agent`](/languages/fr/dep/obj-agent) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/obj-agent.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/obj-agent.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 196 words</summary>

*Shortdef: agentive object* · [Open original page](/languages/fr/dep/obj-agent)

In a causative construction the `obj:agent` relation attaches the infinitive verb to his agent, when the latter is the syntactical object of the sentence
(this initial agent has been demoted and became the object of the causative construction).
For example, in the following sentence, _ses petits_ is the true agent of the verb "sauter" (_Ses petits ont sauté dans la mare_).
This nominal phrase can be pronominalized as follows: _La cane les a fait sauter dans la mare._ The use of the pronoun _les_ clearly shows that _ses petits_ is the syntactical object of the sentence.

```sdparse
La cane a fait sauter ses petits dans la mare. \n The duck made its ducklings jump into the pond.
aux:caus(sauter,fait)
nsubj:caus(sauter,cane)
obj:agent(sauter,petits)
```

```sdparse
Mon père a une femme de ménage. Il la fait venir le mercredi. \n My father has a cleaning lady. He makes her come on wednesdays.
aux:caus(venir,fait)
nsubj:caus(venir,Il)
obj:agent(venir,la)
```

The infinitive verb governs the syntactical subject of the sentence (i.e. the causer) with a [`nsubj:caus`](https://universaldependencies.org/languages/fr/dep/nsubj-caus) relation and the causative verb with an [`aux:caus`](https://universaldependencies.org/languages/fr/dep/aux-caus) relation.

N.B.: For more details about the analysis of causatives see [this page](http://universaldependencies.org/fr/specific-syntax.html#causative).

</details>

</details>
