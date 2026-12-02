# `csubj:pass` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/csubj-pass.html)

## UD General Definition

**`csubj:pass`** — *clausal passive subject* ([UD General ↗](https://universaldependencies.org/u/dep/csubj-pass.html))

> A clausal passive subject is a clausal syntactic subject of a passive clause.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/csubj-pass), [`fr`](/languages/fr/dep/csubj-pass), [`it`](/languages/it/dep/csubj-pass), [`pt`](/languages/pt/dep/csubj-pass), [`ro`](/languages/ro/dep/csubj-pass), [`lij`](/languages/lij/dep/csubj-pass)

No dedicated `dep/csubj-pass.md` page in: `ca`, `gl`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | clausal passive subject | 58 | 1 | [`es/dep/csubj-pass`](/languages/es/dep/csubj-pass) |
| **French** | `fr` | Tier 1 | clausal passive subject | 72 | 1 | [`fr/dep/csubj-pass`](/languages/fr/dep/csubj-pass) |
| **Italian** | `it` | Tier 1 | clausal passive subject | 108 | 3 | [`it/dep/csubj-pass`](/languages/it/dep/csubj-pass) |
| **Portuguese** | `pt` | Tier 1 | clausal passive subject | 63 | 1 | [`pt/dep/csubj-pass`](/languages/pt/dep/csubj-pass) |
| **Romanian** | `ro` | Tier 1 | clausal passive subject | 50 | 1 | [`ro/dep/csubj-pass`](/languages/ro/dep/csubj-pass) |
| **Ligurian** | `lij` | Tier 2 | clausal passive subject | 124 | 1 | [`lij/dep/csubj-pass`](/languages/lij/dep/csubj-pass) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/csubj-pass.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/csubj-pass.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 54 words</summary>

*Shortdef: clausal passive subject* · [Open original page](/languages/es/dep/csubj-pass)

The relation `csubj:pass` is a subtype of [`csubj`](https://universaldependencies.org/languages/es/dep/csubj) and it is used for a clause that functions
as the subject of another, passive clause.


```sdparse
Es sabido que Maria llega siempre tarde . \n It is known that Maria arrives always late .
csubj:pass(sabido, llega)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 68 words</summary>

*Shortdef: clausal passive subject* · [Open original page](/languages/fr/dep/csubj-pass)

A clausal passive subject is a clausal syntactic subject of a passive clause.
It is not a very common construction in French (5 occurrences in the 7 corpora).
In the example below, _qu'il avait triché_ is the clausal subject.

```sdparse
Qu'il avait triché était cru par tout le monde \n That he cheated was believed by everyone
csubj:pass(cru, triché)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 102 words</summary>

*Shortdef: clausal passive subject* · [Open original page](/languages/it/dep/csubj-pass)

A clausal passive subject is a clausal syntactic subject of a passive clause (or more generally, any voice where the proto-agent argument does not become the subject of the clause). 

```sdparse
Ci viene spiegato come fossero fatti , in gran parte , da giovani ebrei 
csubj:pass(spiegato, fatti)
aux:pass(spiegato, viene)
iobj(spiegato, Ci)
aux(fatti, fossero)
mark(fatti, come)
```
```sdparse
Gli venne chiesto se si ricordasse di Honoré
csubj:pass(chiesto, ricordasse)
```
```sdparse
Mi è stato detto che il gruppo socialista vorrebbe che questo punto venisse ritirato
csubj:pass(detto, vorrebbe)
ccomp(vorrebbe, ritirato)
iobj(detto, Mi)
aux(detto, è)
aux:pass(detto, stato)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 59 words</summary>

*Shortdef: clausal passive subject* · [Open original page](/languages/pt/dep/csubj-pass)

A clausal passive subject is a clausal syntactic subject of a passive
clause (or more generally, any voice where the proto-agent argument does not become the subject
of the clause). In the example below, *que ele mentiu* is the subject.

```sdparse
Que ela mentiu foi suspeito por todos.
csubj:pass(suspeito, mentiu)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 46 words</summary>

*Shortdef: clausal passive subject* · [Open original page](/languages/ro/dep/csubj-pass)

A clausal passive subject is a clausal syntactic subject of a passive clause:

```sdparse
Cine a încălcat legea a fost pedepsit de instanță . \n Who has broken law-the has been punished by court .
csubj:pass(pedepsit, încălcat)
```

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 120 words</summary>

*Shortdef: clausal passive subject* · [Open original page](/languages/lij/dep/csubj-pass)

The `csubj:pass` relation is used for a clause that functions as the syntactic subject of a passive predicate.

```conllu
1	l’	l'	PART	_	_	4	dep	_	SpaceAfter=No
2	é	ëse	AUX	_	_	4	aux	_	Gloss=has
3	stæto	ëse	AUX	_	_	4	aux:pass	_	Gloss=been
4	deçiso	deçidde	VERB	_	_	0	root	_	Gloss=decided
5	de	de	ADP	_	_	6	mark	_	Gloss=to
6	serrâ	serrâ	VERB	_	_	4	csubj:pass	_	Gloss=close
7	a	o	DET	_	_	8	det	_	Gloss=the
8	stradda	stradda	NOUN	_	_	6	obj	_	Gloss=road

```

A clausal subject of a non-passive predicate takes the plain [`csubj`](https://universaldependencies.org/u/dep/csubj.html) relation.

</details>

</details>
