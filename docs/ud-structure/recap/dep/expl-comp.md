# `expl:comp` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/expl.html)

## UD General Definition

*Language-specific subtype of universal relation **`expl`** (expletive) — not defined as a separate universal page in UD General ([`expl` in UD General ↗](https://universaldependencies.org/u/dep/expl.html)).*

> This relation captures expletive or pleonastic nominals. These are nominals that appear in an argument position of a predicate but which do not themselves satisfy any of the semantic roles of the predicate. The main predicate of the clause (the verb or predicate adjective or noun) is the governor. In English, this is the case for some uses of *it* and *there*: the existential *there*, and *it* when used in extraposition constructions.  (Note that both *it* and *there* also have non-expletive uses.)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a></li></ul></div>

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/expl-comp)

No dedicated `dep/expl-comp.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | expletive | 96 | 3 | [`fr/dep/expl-comp`](/languages/fr/dep/expl-comp) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/expl-comp.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/expl-comp.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 88 words</summary>

*Shortdef: expletive* · [Open original page](/languages/fr/dep/expl-comp)

The `expl:comp` relation is used for passive constructions (with the lemma *se* for the dependent).
A few other lemmas can be used with this relation: *y*, *en* and *le*

```sdparse
Max s' ennuie \n Max is bored
expl:comp(ennuie,s')
```

```sdparse
Il y a un problème \n There is a problem
expl:comp(a,y)
expl:subj(a,Il)
```

```sdparse
Max s' en tirait facilement \n Max got off easily
expl:comp(tirait,en)
```

**NB**: Due to conversion from [SUD](https://surfacesyntacticud.org/), these cases are annotated [`dep:comp`](https://universaldependencies.org/languages/fr/dep/dep-comp) in **UD_French-GSD** and in **UD_French-Spoken**.

</details>

</details>
