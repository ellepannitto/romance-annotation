# `conj:reform` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/conj.html)

## UD General Definition

*Language-specific subtype of universal relation **`conj`** (conjunct) — not defined as a separate universal page in UD General ([`conj` in UD General ↗](https://universaldependencies.org/u/dep/conj.html)).*

> A conjunct is the relation between two elements connected by a
> coordinating conjunction, such as _and, or,_ etc. Coordinate structures 
> are in principle symmetrical, but the first conjunction is by convention 
> treated as the parent (or “technical head”) of all subsequent coordinated clauses 
> via the `conj` relation.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q16-foreign-and-typos">16. Foreign expressions, typos &amp; spoken disfluencies</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`fr`](/languages/fr/dep/conj-reform), [`it`](/languages/it/dep/conj-reform)

No dedicated `dep/conj-reform.md` page in: `ca`, `es`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | reformulation | 79 | 1 | [`fr/dep/conj-reform`](/languages/fr/dep/conj-reform) |
| **Italian** | `it` | Tier 1 | reformulation | 179 | 1 | [`it/dep/conj-reform`](/languages/it/dep/conj-reform) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/conj-reform.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/conj-reform.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 73 words</summary>

*Shortdef: reformulation* · [Open original page](/languages/fr/dep/conj-reform)

The relation `conj:reform` is used in spoken data, when the speaker reformulates an utterance.
The first element is a complete utterance (for incomplete utterances, the relation `reparandum` is used).
The second element is a reformulation of the first.

```sdparse
en fait j' habite dans une maison en banlieue , la banlieue parisienne \n Actually, I live in a house in the suburbs—the Paris suburbs
conj:reform(banlieue-9, banlieue-12)
```

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 172 words</summary>

*Shortdef: reformulation* · [Open original page](/languages/it/dep/conj-reform)

The specialization is used in KIParla, a corpus of spoken Italian, for reformulations: the speaker repeats or rephrases an expression, usually to specify or correct it, and the second expression is attached to the first. No coordinating conjunction is involved and the two expressions refer to the same thing. Unlike [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), the first expression is not abandoned: it remains part of the utterance.

```conllu
**text = le mando una mail oggi quindi oggi stesso e**
1	le	le	PRON	_	_	2	iobj	_	_
2	mando	mandare	VERB	_	_	0	root	_	_
3	una	uno	DET	_	_	4	det	_	_
4	mail	mail	NOUN	_	_	2	obj	_	_
5	oggi	oggi	ADV	_	_	2	advmod	_	_
6	quindi	quindi	ADV	_	_	2	advmod	_	_
7	oggi	oggi	ADV	_	_	5	conj:reform	_	_
8	stesso	stesso	ADJ	_	_	7	amod	_	_
9	e	e	CCONJ	_	_	2	cc	_	_
```

</details>

</details>
