# `det:poss` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/det-poss.html)

## UD General Definition

**`det:poss`** — *possessive determiner* ([UD General ↗](https://universaldependencies.org/u/dep/det-poss.html))

> Whenever there is a possessive determiner, <code>det:poss</code> should be used instead of <code>det</code>. All possessive determiners have the feature <code>Possessive</code> defined as <code>Yes</code> and the only instances of the <code>det:poss</code> relation attested in the Italian Treebank appear with those elements.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q08-possessives-det">08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/det-poss), [`scn`](/languages/scn/dep/det-poss)

No dedicated `dep/det-poss.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | possessive determiner | 74 | 2 | [`it/dep/det-poss`](/languages/it/dep/det-poss) |
| **Sicilian** | `scn` | Tier 2 | possessive determiner | 63 | 1 | [`scn/dep/det-poss`](/languages/scn/dep/det-poss) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/det-poss.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/det-poss.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 68 words</summary>

*Shortdef: possessive determiner* · [Open original page](/languages/it/dep/det-poss)

Whenever there is a possessive determiner, <code>det:poss</code> should be used instead of <code>det</code>. All possessive determiners have the feature <code>Possessive</code> defined as <code>Yes</code> and the only instances of the <code>det:poss</code> relation attested in the Italian Treebank appear with those elements.

```sdparse
Sarà mia cura verificare . 
det:poss(cura, mia)
```
```sdparse
Ha da poco annunciato le proprie dimissioni . 
det:poss(dimissioni, proprie)
```

</details>

<details open>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 58 words</summary>

*Shortdef: possessive determiner* · [Open original page](/languages/scn/dep/det-poss)

Whenever there is a possessive determiner, <code>det:poss</code> should be used instead of <code>det</code>. All possessive determiners have the feature <code>Possessive</code> defined as <code>Yes</code> and the only instances of the <code>det:poss</code> relation attested in the Italian Treebank appear with those elements.

```sdparse
ci livau i manu dî so spaḍḍi. 
det:poss(spaḍḍi, so)
```

</details>

</details>
