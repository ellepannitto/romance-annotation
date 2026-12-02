# `obj:lvc` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/obj.html)

## UD General Definition

*Language-specific subtype of universal relation **`obj`** (object) — not defined as a separate universal page in UD General ([`obj` in UD General ↗](https://universaldependencies.org/u/dep/obj.html)).*

> The object of a verb is the second most core argument of a verb after the subject.
> Typically, it is the noun phrase that denotes the entity acted upon or which undergoes a change of state or motion (the proto-patient).

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/dep/obj-lvc)

No dedicated `dep/obj-lvc.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | object of a light verb | 61 | 1 | [`fr/dep/obj-lvc`](/languages/fr/dep/obj-lvc) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/obj-lvc.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/obj-lvc.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 59 words</summary>

*Shortdef: object of a light verb* · [Open original page](/languages/fr/dep/obj-lvc)

Only a few light verb constructions are annotated in **UD_French-GSD** and in **UD_French-Spoken**.
In other cases, the relation [`obj`](https://universaldependencies.org/languages/fr/dep/obj) is used without extension.

```sdparse
La bataille a lieu le 5 janvier \n The battle takes place on January 5
obj:lvc(a,lieu)
```

See more examples in [UD_French-GSD](http://match.grew.fr/?corpus=UD_French-GSD@2.16&relation=obj:lvc) or in [UD_French-Spoken](http://match.grew.fr/?corpus=UD_French-Spoken@2.16&relation=obj:lvc).

</details>

</details>
