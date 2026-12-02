# `SCONJ` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/SCONJ.html)

## UD General Definition

**`SCONJ`** — *subordinating conjunction* ([UD General ↗](https://universaldependencies.org/u/pos/SCONJ.html))

> A subordinating conjunction is a word that links a subordinate clause to its head.
>
> Common subtypes of subordinating conjunctions are:
>
> * Conjunctions that mark complement clauses, like [en] _that_ or _whether_
> * Conjunctions that mark adverbial clauses of different types, like [en] _because_ (causal) or _although_ (concessive)
> * Non-pronominal relativizers, like [he] _še_.
>
> Clarifications on how to distinguish the second type from `ADP`/`CCONJ` and the third type from `PRON`:

**Documented in 5/14 curated varieties**: [`es`](/languages/es/pos/SCONJ), [`fr`](/languages/fr/pos/SCONJ), [`it`](/languages/it/pos/SCONJ), [`pt`](/languages/pt/pos/SCONJ), [`fro`](/languages/fro/pos/SCONJ)

No dedicated `pos/SCONJ.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | subordinating conjunction | 98 | 0 | [`es/pos/SCONJ`](/languages/es/pos/SCONJ) |
| **French** | `fr` | Tier 1 | subordinating conjunction | 66 | 0 | [`fr/pos/SCONJ`](/languages/fr/pos/SCONJ) |
| **Italian** | `it` | Tier 1 | subordinating conjunction | 140 | 0 | [`it/pos/SCONJ`](/languages/it/pos/SCONJ) |
| **Portuguese** | `pt` | Tier 1 | subordinating conjunction | 173 | 0 | [`pt/pos/SCONJ`](/languages/pt/pos/SCONJ) |
| **Old French** | `fro` | Tier 3 | subordinating conjunction | 40 | 0 | [`fro/pos/SCONJ`](/languages/fro/pos/SCONJ) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/SCONJ.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/SCONJ.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 93 words</summary>

*Shortdef: subordinating conjunction* · [Open original page](/languages/es/pos/SCONJ)

**Definition**

A subordinating conjunction is a conjunction that links constructions by making one of them a constituent of the other. The subordinating conjunction typically marks the incorporated constituent which has the status of a "subordinate" clause.

In Spanish, we recognize these two subclasses as subordinating conjunctions:

* Complementizers, such as _como_ "like", _que_ "that", _mientras_ "while", _si_ "if".
* Adverbial clause introducers, such as _como_ "like", _cuando_ "when", _ya que_ "since" or _porque_ "because" when introducing a clause, not a nominal.

For coordinating conjunctions, see [`CCONJ`](https://universaldependencies.org/languages/es/pos/CCONJ).

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 60 words</summary>

*Shortdef: subordinating conjunction* · [Open original page](/languages/fr/pos/SCONJ)

**Definition**

A subordinating conjunction is a conjunction that links constructions by making one of them a constituent of the other.

**Examples**

- _quand_ "when"
- _parce que_ "because": for multiword subordinating conjunction of the sort (e.g., _afin que_, _avant que_), _que_ is tagged as `SCONJ` and the first term is tagged as `ADV`.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 133 words</summary>

*Shortdef: subordinating conjunction* · [Open original page](/languages/it/pos/SCONJ)

**Definition**

A subordinating conjunction is a conjunction that links constructions
by making one of them a constituent of the other. The subordinating
conjunction typically marks the incorporated constituent which has the
status of a (subordinate) clause.

We recognize these two subclasses as subordinating conjunctions:

* Complementizers, _come_ "like", _che_ "that", _mentre_ "while", _se_ "if"
* Adverbial clause introducers, _come_ "like", _quando_ "when", _poiché, perché_ "since", or _prima_ "before" (when introducing a clause not a nominal)

For _coordinating conjunctions_ see [`CCONJ`](https://universaldependencies.org/languages/it/pos/CCONJ).

**Corresponding language-specific part-of-speech tags**

CS: Subordinative conjunction

**Examples**

- _Credo <b>che</b> verrà._ "I believe that he will come" 
- _È successo <b>mentre</b> ero al lavoro._ "It happened while I was at work"
- _Vado a casa <b>prima che</b> piova._ "I go home before it starts raining"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 62 words</summary>

*Shortdef: subordinating conjunction* · [Open original page](/languages/pt/pos/SCONJ)

**Definition**

A subordinating conjunction is a conjunction that links constructions
by making one of them a constituent of the other. The subordinating
conjunction typically marks the incorporated constituent which has the
status of a (subordinate) clause.

For _coordinating conjunctions,_ see [`CCONJ`](https://universaldependencies.org/languages/pt/pos/CCONJ).

**Examples**

- _que_ as in _Ele disse <b>que</b> ele viria._
- _se_
- _porque_

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 34 words</summary>

*Shortdef: subordinating conjunction* · [Open original page](/languages/fro/pos/SCONJ)

**Definition**

A subordinating conjunction is a conjunction that links constructions by making one of them a constituent of the other.

**Examples**

- _que, quant, cume, cum, si/se_

</details>

</details>
