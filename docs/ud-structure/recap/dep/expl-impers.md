# `expl:impers` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/expl-impers.html)

## UD General Definition

**`expl:impers`** — *impersonal expletive* ([UD General ↗](https://universaldependencies.org/u/dep/expl-impers.html))

> The relation <code>expl:impers</code> is a sub-class of `expl`, specific for the impersonal use of the reflexive clitic pronoun.
> While the default function of a reflexive pronoun is to signal that the subject applies a transitive action to itself (i.e., the
> reflexive pronoun is an object coreferential with the subject), the impersonal construction can be used with any verb, transitive
> or intransitive. The clitic is formally identical with a reflexive object but it does not fill the object slot in these constructions
> and if the verb is transitive, its real object still occurs in the clause and fills the slot. The reflexive clitic is not a subject
> either; in fact there is no subject at all, which is the defining property of impersonal constructions. If the verb must express
> subject agreement, it will take a default form (this depends on the language, a typical example would be 3rd person singular).

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/expl-impers), [`lij`](/languages/lij/dep/expl-impers)

No dedicated `dep/expl-impers.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | impersonal expletive | 139 | 3 | [`it/dep/expl-impers`](/languages/it/dep/expl-impers) |
| **Ligurian** | `lij` | Tier 2 | impersonal expletive | 87 | 1 | [`lij/dep/expl-impers`](/languages/lij/dep/expl-impers) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/expl-impers.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/expl-impers.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 132 words</summary>

*Shortdef: impersonal expletive* · [Open original page](/languages/it/dep/expl-impers)

The relation <code>expl:impers</code> is a sub-class of <code>expl</code>, specific for the impersonal use of the clitic pronoun *si*. We can have an impersonal construction for every verb (transitive or intransitive) when the role of subject is played by the clitic itself, as an undefined subject.

```sdparse
Si prevede che viaggerà .
expl:impers(prevede, Si)
```

If there's a clitic in a construction with a modal or an auxiliary verb, then generally it is an impersonal construction. 

```sdparse
Si può procedere a sequestro .
expl:impers(procedere, Si)
```

In the construction with both *ci* and *si* (construction of the impersonal *ci*), the first clitic is marked as <code>expl</code>, while *si* as <code>expl:impers</code>, as follows.  

```sdparse
E' stata quello che ci si attendeva .
expl:impers(attendeva, si)
expl(attendeva, ci)
```

</details>

<details open>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 82 words</summary>

*Shortdef: impersonal expletive* · [Open original page](/languages/lij/dep/expl-impers)

The `expl:impers` relation is used for impersonal _se_ in clauses with no syntactic subject. The verb shows default third-person singular agreement. In _se perde conoscensa_ “one loses consciousness”, _conoscensa_ remains [`obj`](https://universaldependencies.org/u/dep/obj.html).

```conllu
1	se	se	PRON	_	_	2	expl:impers	_	Gloss=one
2	perde	perde	VERB	_	Number=Sing|Person=3	0	root	_	Gloss=loses
3	conoscensa	conoscensa	NOUN	_	_	2	obj	_	Gloss=consciousness

```

In reflexive passives with a syntactic subject, the clitic takes [`expl:pass`](https://universaldependencies.org/languages/lij/dep/expl-pass) instead.

</details>

</details>
