# `aux:tense` — Syntactic Relation Comparison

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

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/07-simple-clauses?id=q04-aux-and-modals">04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) &amp; stale auxpass</a> <em>(2.2 Simple clauses)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/aux-tense)

No dedicated `dep/aux-tense.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | tense auxiliary | 85 | 2 | [`fr/dep/aux-tense`](/languages/fr/dep/aux-tense) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/aux-tense.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/aux-tense.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 79 words</summary>

*Shortdef: tense auxiliary* · [Open original page](/languages/fr/dep/aux-tense)

In 4 French corpora (**UD_French-GSD**, **UD_French-Sequoia**, **UD_French-FQB** and **UD_French-PUD**), tense auxiliaries are annotated with the `aux:tense` relation.
The 3 other French corpora used the `aux` relation in this case.

In French, both _être_ and _avoir_ can be used as tense auxiliaries.

```sdparse
Aldrin s' est marié trois fois \n Aldrin has been married three times
aux:tense(marié,est)
```

```sdparse
On a construit sur les ruines \n We built on the ruins
aux:tense(construit,a)
```

</details>

</details>
