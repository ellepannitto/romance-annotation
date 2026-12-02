# `obl:mod` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/obl.html)

## UD General Definition

*Language-specific subtype of universal relation **`obl`** (oblique nominal) — not defined as a separate universal page in UD General ([`obl` in UD General ↗](https://universaldependencies.org/u/dep/obl.html)).*

> The `obl` relation is used for a nominal dependent of a verbal, adjectival or adverbial expression or a nominal predication, with the nominal dependent functioning as a non-core (oblique) argument or modifier. (A nominal is any expression headed by a word tagged `NOUN`, `PRON` or `PROPN`, or some elliptical version of such an expression.)

**Documented in 3/14 curated varieties**: [`fr`](/languages/fr/dep/obl-mod), [`fro`](/languages/fro/dep/obl-mod), [`frm`](/languages/frm/dep/obl-mod)

No dedicated `dep/obl-mod.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | oblique modifier | 74 | 1 | [`fr/dep/obl-mod`](/languages/fr/dep/obl-mod) |
| **Old French** | `fro` | Tier 3 | non-argumental or redundant adverbial pronouns | 110 | 2 | [`fro/dep/obl-mod`](/languages/fro/dep/obl-mod) |
| **Middle French** | `frm` | Tier 3 | adverbial modifier confusable with an oblique dependent | 47 | 1 | [`frm/dep/obl-mod`](/languages/frm/dep/obl-mod) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/obl-mod.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/obl-mod.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 69 words</summary>

*Shortdef: oblique modifier* · [Open original page](/languages/fr/dep/obl-mod)

**UD_French-Spoken**, **UD_French-Sequoia** and **UD_French-GSD** use the `obl:mod` relation for nominal adjuncts.
They can be (but are not always) introduced by a preposition.

Here is an example from **UD_French-Spoken** :

```sdparse
oui oui je prends le métro le matin à huit heures et demie \n yes i take the underground in the morning at eight thirty
obl:mod (prends, heures)
obl:mod (prends, matin)
```

</details>

<details open>
<summary><strong>Old French (<code>fro</code>)</strong> — 49 words</summary>

*Shortdef: non-argumental or redundant adverbial pronouns* · [Open original page](/languages/fro/dep/obl-mod)

This covers spatial uses of *y*/*i* and *en*:

```sdparse
si i voit ele chelui qui avoit esté ses barons
obl:mod(voit, i)
```

Redundant *en* also fall under this label:

```sdparse
si en eut pitié du marchis
obl:mod(eut, en)
```

</details>

<details open>
<summary><strong>Middle French (<code>frm</code>)</strong> — 47 words</summary>

*Shortdef: adverbial modifier confusable with an oblique dependent* · [Open original page](/languages/frm/dep/obl-mod)

The double labelling accounts for the difficulty to decide between [`obl`](https://universaldependencies.org/u/dep/obl.html) and [`advmod`](https://universaldependencies.org/u/dep/advmod.html)
relations (_en_ and _i_).


```sdparse
et y fist tendre ses pavillions
cc:nc(fist, et)
obl:mod(fist, y)
xcomp(fist, tendre)
obj(tendre, pavillons)
det(pavillons, ses)
```

</details>

</details>
