# `iobj:agent` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/iobj.html)

## UD General Definition

*Language-specific subtype of universal relation **`iobj`** (indirect object) — not defined as a separate universal page in UD General ([`iobj` in UD General ↗](https://universaldependencies.org/u/dep/iobj.html)).*

> | | WARNING |
> |-----------|--------|
> | ⚠️ | The traditional term "indirect object", associated with morphosyntactic encoding of certain types of arguments (especially datives/recipients) in a clause, has a wide range of interpretations across languages and linguistic frameworks. In UD, universal-level relations do not distinguish arguments and adjuncts; rather, the distinction is between [core arguments and oblique modifiers](/u/overview/syntax.html#core-arguments-vs-oblique-modifiers). `iobj` must only be used for core arguments, never for obliques, as described below. The naming of this relation may be changed in the next major revision of the UD guidelines. |
>
> In UD, the indirect object of a verb is any nominal phrase that is a core
> argument of the verb but is not its subject or (direct) [object](obj).
> The prototypical example is the recipient of ditransitive verbs of
> exchange:

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/iobj-agent)

No dedicated `dep/iobj-agent.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | agentive indirect object | 171 | 2 | [`fr/dep/iobj-agent`](/languages/fr/dep/iobj-agent) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/iobj-agent.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/iobj-agent.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 166 words</summary>

*Shortdef: agentive indirect object* · [Open original page](/languages/fr/dep/iobj-agent)

In a causative construction, the `iobj:agent` relation attaches the infinitive verb to his agent, when the latter is the syntactical indirect object of the sentence
(this initial agent has been demoted and became an indirect object in the causative construction).
For example, in the following sentences, the use of the pronouns _leur_ and _lui_ shows that these pronouns are indirect objects (see the page on the [`iobj`](https://universaldependencies.org/languages/fr/dep/iobj) relation).

```sdparse
Marie leur fait manger des épinards pour la première fois. \n Marie made them eat spinach for the first time.
aux:caus(manger,fait)
nsubj:caus(manger,Marie)
iobj:agent(manger,leur)
```

```sdparse
Ils lui ont fait vivre les pires vacances de sa vie. \n They made her spend the worst holidays she had ever had.
aux:caus(vivre,fait)
nsubj:caus(vivre,Ils)
iobj:agent(vivre,lui)
```

The infinitive verb governs the syntactical subject of the sentence (i.e. the causer) with a [`nsubj:caus`](https://universaldependencies.org/languages/fr/dep/nsubj-caus) relation and the causative verb with an [`aux:caus`](https://universaldependencies.org/languages/fr/dep/aux-caus) relation.

N.B.: For more details about the analysis of causatives see [this page](http://universaldependencies.org/fr/specific-syntax.html#causative).

</details>

</details>
