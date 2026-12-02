# `goeswith` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/goeswith.html)

## UD General Definition

**`goeswith`** — *goes with* ([UD General ↗](https://universaldependencies.org/u/dep/goeswith.html))

> This relation links two or more parts of a word that are separated in text that is not well edited.
> These parts should be written together as one word according to the orthographic rules of a given language.
> The head is always the first part, the other parts are attached to it with the `goeswith` relation
> (for consistency, similarly as in `flat`, `fixed` and `conj`).
>
> The first part of the word is given the part of speech that the word would have been given if written together,
> while the later parts of the word are given the POS `X`. Similarly, only the first part can have a lemma
> and morphological features. And while the annotation of morphological features is optional, if the treebank
> does have features, then `Typo``=Yes` must be used with the `goeswith` head.
>
> Note also that only the last word part may be annotated with `SpaceAfter=No`.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q16-foreign-and-typos">16. Foreign expressions, typos &amp; spoken disfluencies</a></li></ul></div>

**Documented in 3/14 curated varieties**: [`fr`](/languages/fr/dep/goeswith), [`it`](/languages/it/dep/goeswith), [`pt`](/languages/pt/dep/goeswith)

No dedicated `dep/goeswith.md` page in: `ca`, `es`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | goes with | 127 | 1 | [`fr/dep/goeswith`](/languages/fr/dep/goeswith) |
| **Italian** | `it` | Tier 1 | goes with | 44 | 2 | [`it/dep/goeswith`](/languages/it/dep/goeswith) |
| **Portuguese** | `pt` | Tier 1 | goes with | 53 | 1 | [`pt/dep/goeswith`](/languages/pt/dep/goeswith) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/goeswith.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/goeswith.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 122 words</summary>

*Shortdef: goes with* · [Open original page](/languages/fr/dep/goeswith)

This relation links two parts of a word that are separated in text that is not well edited, or due to tokenization errors.


|                      |        UD_French-GSD |    UD_French-Sequoia |        UD_French-FQB |        UD_French-PUD |     UD_French-ParTUT |        UD_French-FTB |     UD_French-Spoken |
|----------------------|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|
|             goeswith | [34](http://match.grew.fr/?corpus=UD_French-GSD@2.7&relation=goeswith) [0.01%] | [2](http://match.grew.fr/?corpus=UD_French-Sequoia@2.7&relation=goeswith) [0.00%] | [1](http://match.grew.fr/?corpus=UD_French-FQB@2.7&relation=goeswith) [0.00%] | [3](http://match.grew.fr/?corpus=UD_French-PUD@2.7&relation=goeswith) [0.01%] | [1](http://match.grew.fr/?corpus=UD_French-ParTUT@2.7&relation=goeswith) [0.00%] |      **===========** |      **===========** |

This relation is rarely used in the French treebank.
Most of the times, it is used in cases where the `-` character is missing in the original text like in *lui même* (should be *lui-même*).

```sdparse
Nous avons testé le restaurant ce week end \n We tested this restaurant this week-end
goeswith(week,end)
```

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 38 words</summary>

*Shortdef: goes with* · [Open original page](/languages/it/dep/goeswith)

<code>goeswith</code> is used in (very few) cases of not well-edited text.

```sdparse
1 ° gennaio
goeswith(1, °)
amod(gennaio, 1)
```
```sdparse
Sta sera tempesta più grande di ieri
goeswith(Sta, sera)
```

</details>

<details open>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 48 words</summary>

*Shortdef: goes with* · [Open original page](/languages/pt/dep/goeswith)

This relation links two parts of a word that are separated in text
that is not well edited.
The head is in some sense the “main” part, often the second part.

```sdparse
Computa dor é um aparelho .
goeswith(Computa, dor)
```

</details>

</details>
