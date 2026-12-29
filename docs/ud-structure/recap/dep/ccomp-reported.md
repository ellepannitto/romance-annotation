# `ccomp:reported` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/ccomp.html)

## UD General Definition

*Language-specific subtype of universal relation **`ccomp`** (clausal complement) — not defined as a separate universal page in UD General ([`ccomp` in UD General ↗](https://universaldependencies.org/u/dep/ccomp.html)).*

> A clausal complement of a verb or adjective is a dependent clause 
> which is a core argument. That is, it functions like an object of the verb, or
> adjective.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/10-other-constructions?id=q13-clefts-and-reported-speech">13. Cleft sentences &amp; reported speech (advcl:cleft, ccomp:reported vs. ccomp:speech)</a> <em>(2.5 Other constructions)</em></li></ul></div>

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/ccomp-reported), [`scn`](/languages/scn/dep/ccomp-reported)

No dedicated `dep/ccomp-reported.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | reported speech | 34 | 1 | [`it/dep/ccomp-reported`](/languages/it/dep/ccomp-reported) |
| **Sicilian** | `scn` | Tier 2 | reported speech | 29 | 1 | [`scn/dep/ccomp-reported`](/languages/scn/dep/ccomp-reported) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/ccomp-reported.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/ccomp-reported.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 29 words</summary>

*Shortdef: reported speech* · [Open original page](/languages/it/dep/ccomp-reported)

This subtypes is used to mark reported speech

```sdparse
rispuose mi : « Non omo , omo già fui
ccomp:reported(rispuose, omo)
```

</details>

<details open>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 24 words</summary>

*Shortdef: reported speech* · [Open original page](/languages/scn/dep/ccomp-reported)

This subtypes is used to mark reported speech.

```sdparse
e dissi: -"Sugnu cu Lillu
ccomp:reported(dissi, Lillu)
```

</details>

</details>
