# `advcl:cleft` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/advcl.html)

## UD General Definition

*Language-specific subtype of universal relation **`advcl`** (adverbial clause modifier) — not defined as a separate universal page in UD General ([`advcl` in UD General ↗](https://universaldependencies.org/u/dep/advcl.html)).*

> An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.),
> as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose
> clause, etc. The dependent must be clausal (or else it is an `advmod`) and the dependent is the main predicate of the clause.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/10-other-constructions?id=q13-clefts-and-reported-speech">13. Cleft sentences &amp; reported speech (advcl:cleft, ccomp:reported vs. ccomp:speech)</a> <em>(2.5 Other constructions)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/advcl-cleft)

No dedicated `dep/advcl-cleft.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | cleft adverbial clause modifier | 226 | 6 | [`fr/dep/advcl-cleft`](/languages/fr/dep/advcl-cleft) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/advcl-cleft.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/advcl-cleft.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 218 words</summary>

*Shortdef: cleft adverbial clause modifier* · [Open original page](/languages/fr/dep/advcl-cleft)

The `advcl:cleft` relation is used in four corpora.
It is used to link the clefted element and the clause of the cleft sentence.
This link is used for every type of cleft element (nominal phrase, prepositional phrase etc.).

```sdparse
Les vendanges commencent aujourd'hui. C' est un vigneron du coin qui me l'a dit . \n Harvest starts today. It's a wine-grower who told me so.
nsubj:expl(vigneron, C')
advcl:cleft(vigneron, dit)
nsubj(dit, qui)
```

```sdparse
Il y a Marie qui danse dans la pièce. \n Marie dances in the room.
nsubj(a,Il)
advmod(a,y)
obj(a,Marie)
advcl:cleft(Marie,danse)
```


```sdparse
J' ai le mari de ma voisine qui est réparateur de voiture. \n I've got a neighbour whose husband is a car repairer.
nsubj(ai,J')
obj(ai,mari)
advcl:cleft(mari,réparateur)
```

```sdparse
Juliette n'est pas ma confidente. C' est à Camille que je raconte tout. \n Juliette isn't my confidante. I tell everything to Camille.
advcl:cleft(Camille,raconte)
nsubj:expl(Camille,C')
```

```sdparse
Il y a longtemps que j' habite ici. \n I've lived here for a long time.
advcl:cleft(longtemps, habite)
nsubj:expl(a,Il)
advmod(a,y)
obj(a,longtemps)
```

```sdparse
Nager avec les dauphins ne me fait pas rêver. C' est explorer la forêt tropicale qui m' intéresse. \n Swimming with the dolphins isn't my dream. It's exploring the rainforest that interests me.
advcl:cleft(explorer, intéresse.)
nsubj:expl(explorer,C')
```

</details>

</details>
