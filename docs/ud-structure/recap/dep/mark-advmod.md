# `mark:advmod` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/mark.html)

## UD General Definition

*Language-specific subtype of universal relation **`mark`** (marker) — not defined as a separate universal page in UD General ([`mark` in UD General ↗](https://universaldependencies.org/u/dep/mark.html)).*

> A marker is the word marking a clause as subordinate to
> another clause. For a [complement clause](ccomp), this is words like [en] _that_
> or _whether._ For an [adverbial clause](advcl), the marker is typically a
> [subordinating conjunction](../pos/SCONJ) like [en] _while_ or _although._ The marker is a dependent of the
> subordinate clause head. In a [relative clause](https://universaldependencies.org/u/../overview/complex-syntax.html), it is a normally uninflected word, which simply introduces a relative clause, such as [he] _še_. (In this last use, one needs to distinguish between relative clause markers, which are `mark`, from relative pronouns such as [en] _who_ or _that_, which fill a regular verbal argument or modifier grammatical relation.)

**Documented in 1/14 curated varieties**: [`fro`](/languages/fro/dep/mark-advmod)

No dedicated `dep/mark-advmod.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Old French** | `fro` | Tier 3 | adverbial modifier confusable with a subordination marker | 87 | 1 | [`fro/dep/mark-advmod`](/languages/fro/dep/mark-advmod) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/mark-advmod.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/mark-advmod.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Old French (<code>fro</code>)</strong> — 87 words</summary>

*Shortdef: adverbial modifier confusable with a subordination marker* · [Open original page](/languages/fro/dep/mark-advmod)

This relation subtype is currently used only for variants of the adverb _coment_ “how”.
Note that it is a divergence from the UD guidelines. Since the word is tagged [`ADV`](https://universaldependencies.org/languages/fro/pos/ADV),
the main relation type should be [`advmod`](https://universaldependencies.org/languages/fro/dep/advmod).

```sdparse
et quant il orent mengié si demanderent de la costume dou chastel et coment ele estoit establie et por quoi
ccomp(demanderent, establie)
cc(establie, et-13)
mark:advmod(establie, coment)
nsubj(establie, ele)
aux:pass(establie, estoit)
conj(coment, quoi)
cc(quoi, et-18)
case(quoi, por)
```

</details>

</details>
