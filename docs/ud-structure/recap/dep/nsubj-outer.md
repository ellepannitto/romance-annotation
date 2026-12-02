# `nsubj:outer` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/nsubj-outer.html)

## UD General Definition

**`nsubj:outer`** — *outer clause nominal subject* ([UD General ↗](https://universaldependencies.org/u/dep/nsubj-outer.html))

> This relation specifies a nominal subject of a copular clause whose predicate is itself a clause, 
> to signal that it is not the subject of the nested clause.
> See discussion of [Predicate Clauses](https://universaldependencies.org/u/../overview/complex-syntax.html#predicate-clauses).

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/nsubj-outer), [`lij`](/languages/lij/dep/nsubj-outer)

No dedicated `dep/nsubj-outer.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | outer clause nominal subject | 131 | 2 | [`it/dep/nsubj-outer`](/languages/it/dep/nsubj-outer) |
| **Ligurian** | `lij` | Tier 2 | outer nominal subject | 170 | 1 | [`lij/dep/nsubj-outer`](/languages/lij/dep/nsubj-outer) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/nsubj-outer.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/nsubj-outer.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 127 words</summary>

*Shortdef: outer clause nominal subject* · [Open original page](/languages/it/dep/nsubj-outer)

As of version 2.10, this relation specifies a nominal subject of a copular clause whose predicate is itself a clause, 
to signal that it is not the subject of the nested clause. Its clausal counterpart is [`csubj:outer`](https://universaldependencies.org/languages/it/dep/csubj).
See discussion of [Predicate Clauses](https://universaldependencies.org/it/overview/complex-syntax.html#predicate-clauses).

```sdparse
-ROOT- L' obiettivo è che quel bambino torni a casa .
nsubj:outer(torni, obiettivo)
cop(torni, è)
mark(torni, che)
nsubj(torni, bambino)
root(-ROOT-, torni)
```

The `:outer` subtype is *not* intended for most nominal subjects of copular clauses—only those where the predicate is itself a clause. 
Plain [`nsubj`](https://universaldependencies.org/languages/it/dep/nsubj) (or another subtype) will be appropriate if the copular clause predicate is a nominal, adjective, etc.:

```sdparse
Le chiavi dei suoi film sono fin troppo leggibili .
nsubj(leggibili, chiavi)
```

</details>

<details open>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 166 words</summary>

*Shortdef: outer nominal subject* · [Open original page](/languages/lij/dep/nsubj-outer)

The `nsubj:outer` relation is used for the nominal subject of a copular clause whose predicate is itself a clause, distinguishing it from any subject internal to the predicate clause.

```conllu
1	l’	o	DET	_	_	2	det	_	Gloss=the|SpaceAfter=No
2	obiettivo	obiettivo	NOUN	_	_	7	nsubj:outer	_	Gloss=goal
3	o	o	PRON	_	_	7	expl	_	Gloss=it
4	l’	l'	PART	_	_	7	dep	_	SpaceAfter=No
5	é	ëse	AUX	_	_	7	cop	_	Gloss=is
6	de	de	ADP	_	_	7	mark	_	Gloss=to
7	passâ	passâ	VERB	_	_	0	root	_	Gloss=exceed
8	i	o	DET	_	_	10	det	_	Gloss=the
9	120mia	120mia	NUM	_	_	10	nummod	_	Gloss=120,000
10	vixitatoî	vixitatô	NOUN	_	_	7	obj	_	Gloss=visitors

```

When an infinitival clause instead functions as the subject of a nominal copular predicate, the nominal predicate is the head and the infinitival clause takes plain [`csubj`](https://universaldependencies.org/u/dep/csubj.html).

</details>

</details>
