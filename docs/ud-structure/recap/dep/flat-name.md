# `flat:name` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/flat-name.html)

## UD General Definition

**`flat:name`** — *names* ([UD General ↗](https://universaldependencies.org/u/dep/flat-name.html))

> The `flat:name` relation is a specialization of `flat` used for names.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/14-syntactic-relations?id=q15-mwe-and-divergent-relations">15. MWEs &amp; inconsistently used relations (fixed, flat, compound, appos, list, dislocated)</a> <em>(3.4 Syntactic relations)</em></li></ul></div>

**Documented in 2/14 curated varieties**: [`fr`](/languages/fr/dep/flat-name), [`it`](/languages/it/dep/flat-name)

No dedicated `dep/flat-name.md` page in: `ca`, `es`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | names | 61 | 1 | [`fr/dep/flat-name`](/languages/fr/dep/flat-name) |
| **Italian** | `it` | Tier 1 | names | 197 | 6 | [`it/dep/flat-name`](/languages/it/dep/flat-name) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/flat-name.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/flat-name.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 55 words</summary>

*Shortdef: names* · [Open original page](/languages/fr/dep/flat-name)

The `flat:name` relation is a specialization of `flat` used for names.

```sdparse
Leur présidente est Shazza Nzingha \n Their president is Shazza Nzingha
flat:name(Shazza, Nzingha)
```

Names are annotated in a flat, head-initial structure, in which all words in the name modify the first one using the <code>flat:name</code> label.

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 186 words</summary>

*Shortdef: names* · [Open original page](/languages/it/dep/flat-name)

The `flat:name` relation is a specialization of `flat` used for names.

```sdparse
Ecco l'arringa di Tiziana Maiolo . 
flat:name(Tiziana, Maiolo)
```

Names are annotated in a flat, head-initial structure, in which all words in the name modify the first one using the <code>flat:name</code> label. This also works for prepositions or determiners and numerals that are part of the names.

```sdparse
Formula 1/NUM . 
flat:name(Formula, 1)
```
```sdparse
Marcello Dell' Utri . 
flat:name(Marcello, Dell')
flat:name(Marcello, Utri)
```

Words joined by <code>flat:name</code> should all be part of a minimal noun phrase; otherwise regular syntactic relations should be used. For organization names with clear syntactic modification structure, the dependencies should reflect the syntactic modification structure using regular syntactic relation. 

```sdparse
L' ordine Mauriziano
det(ordine, L')
amod(ordine, Mauriziano)
```
```sdparse
Il Ministero di gli Interni 
det(Ministero, Il)
nmod(Ministero, Interni)
det(Interni, gli)
case(Interni, di)
```

In addition, regular syntactic relations are used: 

* for a modifying determiner or 
* to connect together the words of a description or name which involve embedded prepositional phrases, sentences, etc.

```sdparse
Università di Pristina 
name(Università, Pristina)
case(Pristina, di)
```

</details>

</details>
