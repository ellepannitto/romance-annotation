# `flat:foreign` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/flat-foreign.html)

## UD General Definition

**`flat:foreign`** — *foreign words* ([UD General ↗](https://universaldependencies.org/u/dep/flat-foreign.html))

> Some treebanks use `flat:foreign` to label sequences of foreign words. These are given
> a linear analysis: the head is the first token in the foreign phrase.
>
> `flat:foreign` does not apply to loanwords or to foreign [names](flat).
> It applies to quoted foreign text incorporated in a sentence/discourse
> of the host language (unless we want to and know how to annotate the
> internal structure according to the syntax of the foreign language).

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q16-foreign-and-typos">16. Foreign expressions, typos &amp; spoken disfluencies</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`fr`](/languages/fr/dep/flat-foreign), [`it`](/languages/it/dep/flat-foreign)

No dedicated `dep/flat-foreign.md` page in: `ca`, `es`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | foreign words | 69 | 1 | [`fr/dep/flat-foreign`](/languages/fr/dep/flat-foreign) |
| **Italian** | `it` | Tier 1 | foreign phrases | 83 | 3 | [`it/dep/flat-foreign`](/languages/it/dep/flat-foreign) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/flat-foreign.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/flat-foreign.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 64 words</summary>

*Shortdef: foreign words* · [Open original page](/languages/fr/dep/flat-foreign)

We use `flat:foreign` to label sequences of foreign words.
These are given a linear analysis: the head is the first token in the foreign phrase.

It applies to quoted foreign text incorporated in a sentence/discourse
of the host language.

```sdparse
C'est le créateur de The Tenth \n He is the creator of The Tenth
flat:foreign(The, Tenth)
```

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 76 words</summary>

*Shortdef: foreign phrases* · [Open original page](/languages/it/dep/flat-foreign)

The `flat:foreign` relation is a specialization of `flat` used for foreign phrases, which cannot be given a compositional analysis.

Phrases are annotated in a flat, head-initial structure, in which all words in the phrase modify the first one using the <code>flat:foreign</code> label.

```sdparse
pro capite
flat:foreign(pro, capite)
```

```sdparse
vertical work station
flat:foreign(vertical, work)
flat:foreign(vertical, station)
```

```sdparse
c' est très facile
flat:foreign(c', est)
flat:foreign(c', très)
flat:foreign(c', facile)
```

</details>

</details>
