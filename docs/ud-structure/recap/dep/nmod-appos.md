# `nmod:appos` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/nmod.html)

## UD General Definition

*Language-specific subtype of universal relation **`nmod`** (nominal modifier) — not defined as a separate universal page in UD General ([`nmod` in UD General ↗](https://universaldependencies.org/u/dep/nmod.html)).*

> The `nmod` relation is used for a nominal dependent of another nominal, except in cases where the dependent modifies a predication. (A nominal is any expression headed by a word tagged `NOUN`, `PRON` or `PROPN`, or some elliptical version of such an expression.)

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/nmod-appos)

No dedicated `dep/nmod-appos.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | nominal modifier apposition | 281 | 11 | [`fr/dep/nmod-appos`](/languages/fr/dep/nmod-appos) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/nmod-appos.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/nmod-appos.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 267 words</summary>

*Shortdef: nominal modifier apposition* · [Open original page](/languages/fr/dep/nmod-appos)

TODO: check this page !!!


The `nmod:appos` relation is used only in **UD_French-Spoken** for appositions which modify nominal elements.
The nominal modifier is not introduced by a preposition (else we use the [`nmod`](https://universaldependencies.org/languages/fr/dep/nmod) relation).
Contrary to the [`appos`](https://universaldependencies.org/languages/fr/dep/appos) relation, the `nmod:appos` relation doesn't respect the prosody of lists.

Here are a few examples:

```sdparse
Le journal Libération a refusé de dévoiler ses sources concernant le dossier Fillon . \n The newspaper Liberation refused to reveal its sources in the fillon case.
nmod:appos(journal, Libération)
nmod:appos(dossier, Fillon)
```

```sdparse
l' affaire Dreyfus
nmod:appos(affaire, Dreyfus)
```

```sdparse
la société Hebrard
nmod:appos(société, Hebrard)
```

```sdparse
la région Auvergne
nmod:appos(région, Auvergne)
```

```sdparse
La rue Faidherbe et la place Voltaire sont situées dans le même quartier. \n Faidherbe street and place Voltaire are located in the same neigbourhood.
nmod:appos(rue, Faidherbe)
nmod:appos(place, Voltaire)
```

```sdparse
Monsieur Dupont habitait près de la ligne Maginot. \n Mister Dupont lived close to the Maginot Line.
nmod:appos(Monsieur, Dupont)
```

N.B.: for phrases like "la ville de Paris" the [`nmod`](https://universaldependencies.org/languages/fr/dep/nmod) relation seems more appropriate because of the preposition (which cannot be removed *la ville Paris)

```sdparse
la ville de Paris
nmod(ville, Paris)
case(Paris, de)
```

The `nmod:appos` relation is used instead of `flat`, for "le président Macron", which follows in French the same pattern as other `nmod:appos`. The relation is also used between first and second name:

```sdparse
le président Macron
nmod:appos(président, Macron)
```

```sdparse
Emmanuel Macron
nmod:appos(Emmanuel, Macron)
```

```sdparse
l’ acteur Gaspard Ulliel
nmod:appos(acteur, Gaspard)
nmod:appos(Gaspard, Ulliel)
```

```sdparse
la rue Victor Hugo
nmod:appos(rue, Victor)
nmod:appos(Victor, Hugo)
```

</details>

</details>
