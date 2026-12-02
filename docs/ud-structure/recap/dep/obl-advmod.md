# `obl:advmod` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/obl.html)

## UD General Definition

*Language-specific subtype of universal relation **`obl`** (oblique nominal) — not defined as a separate universal page in UD General ([`obl` in UD General ↗](https://universaldependencies.org/u/dep/obl.html)).*

> The `obl` relation is used for a nominal dependent of a verbal, adjectival or adverbial expression or a nominal predication, with the nominal dependent functioning as a non-core (oblique) argument or modifier. (A nominal is any expression headed by a word tagged `NOUN`, `PRON` or `PROPN`, or some elliptical version of such an expression.)

**Documented in 1/14 curated varieties**: [`frm`](/languages/frm/dep/obl-advmod)

No dedicated `dep/obl-advmod.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Middle French** | `frm` | Tier 3 | adverbial modifier confusable with an oblique dependent | 118 | 1 | [`frm/dep/obl-advmod`](/languages/frm/dep/obl-advmod) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/obl-advmod.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/obl-advmod.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Middle French (<code>frm</code>)</strong> — 118 words</summary>

*Shortdef: adverbial modifier confusable with an oblique dependent* · [Open original page](/languages/frm/dep/obl-advmod)

The double labelling accounts for the difficulty to decide between [`obl`](https://universaldependencies.org/u/dep/obl.html) and [`advmod`](https://universaldependencies.org/u/dep/advmod.html)
relations (_en_ and _i_).

**TO DO:** The two relations, `obl` and `advmod`, are actually functionally identical,
but the former is used for nominals. The double label should thus be dissolved. If the
UPOS tag is [`PRON`](https://universaldependencies.org/u/pos/PRON.html), the relation should be `obl`. If the UPOS tag is [`ADV`](https://universaldependencies.org/u/pos/ADV.html), the relation
should be `advmod`. Most of the occurrences are currently tagged `ADV`.
Add an actual Middle french example.


```sdparse
Il en apelet e ses dux e ses cuntes
nsubj(apelet, Il)
obl:advmod(apelet, en)
obj(apelet, dux)
cc(dux, e-4)
det(dux, ses-5)
conj(dux, cuntes)
cc(cuntes, e-7)
det(cuntes, ses-8)
```

</details>

</details>
