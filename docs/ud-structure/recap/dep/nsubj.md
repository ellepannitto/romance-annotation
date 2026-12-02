# `nsubj` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/nsubj.html)

## UD General Definition

**`nsubj`** — *nominal subject* ([UD General ↗](https://universaldependencies.org/u/dep/nsubj.html))

> A nominal subject (`nsubj`) is a nominal which is the syntactic subject and the proto-agent of a clause.
> That is, it is in the position that passes typical grammatical test for subjecthood, and this argument is the more agentive,
> the do-er, or the proto-agent of the clause. This nominal may be headed by a noun, 
> or it may be a pronoun or relative pronoun or, in ellipsis contexts, other things such as an adjective.
>
> **New from v2:** The `nsubj` relation is also used for the nominal subject of a passive verb or verb group, even
> though the subject is then not typically the proto-agent argument due to valency changing operations. For languages
> that have a grammaticalized passive transformation, it is strongly recommended to use the subtype `nsubj:pass` in 
> such cases. If the subject is of a copular clause whose predicate is itself a clause, `nsubj:outer` may be used.
>
> The governor of the `nsubj` relation might not always be a verb: when
> the verb is a copular verb, the root of the clause is the complement
> of the copular verb, which can be an adjective or noun, including a noun marked by a preposition,
> as in the examples below.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/nsubj), [`fr`](/languages/fr/dep/nsubj), [`it`](/languages/it/dep/nsubj), [`pt`](/languages/pt/dep/nsubj), [`ro`](/languages/ro/dep/nsubj), [`fro`](/languages/fro/dep/nsubj)

No dedicated `dep/nsubj.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | nominal subject | 80 | 1 | [`es/dep/nsubj`](/languages/es/dep/nsubj) |
| **French** | `fr` | Tier 1 | nominal subject | 153 | 6 | [`fr/dep/nsubj`](/languages/fr/dep/nsubj) |
| **Italian** | `it` | Tier 1 | nominal subject | 195 | 5 | [`it/dep/nsubj`](/languages/it/dep/nsubj) |
| **Portuguese** | `pt` | Tier 1 | nominal subject | 317 | 4 | [`pt/dep/nsubj`](/languages/pt/dep/nsubj) |
| **Romanian** | `ro` | Tier 1 | nominal subject | 37 | 1 | [`ro/dep/nsubj`](/languages/ro/dep/nsubj) |
| **Old French** | `fro` | Tier 3 | nominal subject | 395 | 3 | [`fro/dep/nsubj`](/languages/fro/dep/nsubj) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/nsubj.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/nsubj.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 75 words</summary>

*Shortdef: nominal subject* · [Open original page](/languages/es/dep/nsubj)

A nominal subject is a noun phrase which is the syntactic subject of a clause. The governor of this relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb, which can be an adjective or noun.

```sdparse
Juan ha invitado a Pedro . \n Juan has invited Pedro .
nsubj(invitado, Juan)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 143 words</summary>

*Shortdef: nominal subject* · [Open original page](/languages/fr/dep/nsubj)

The dependency type `nsubj` marks nominal subjects of a clause.
Subjects are direct dependents of the main predicate of the clause, which may be a verb, noun or adjective.

```sdparse
Le plus jeune participant a gagné la course . \n The youngest participant won the race .
nsubj(gagné, participant)
```

```sdparse
Papa est malade . \n Dad is sick .
nsubj(malade, Papa)
```

```sdparse
Maman est une bonne cuisinière . \n Mom is a good cook .
nsubj(cuisinière, Maman)
```

Here are some examples from **UD_French-Spoken** with the `nsubj` relation:

```sdparse
je peux pas vous dire \n I can't tell you
nsubj(peux, je)
```

```sdparse
on est plus confiant \n we are more confident
nsubj(confiant, on)
```

```sdparse
l' art est le reflet de la société \n art is the reflection of society
nsubj(reflet, art)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 186 words</summary>

*Shortdef: nominal subject* · [Open original page](/languages/it/dep/nsubj)

A nominal subject (<code>nsubj</code>) is a nominal which is the syntactic subject of a clause. The governor of this relation is typically a verb with an exceptions: when the verb is a copular verb, the <code>nsubj</code> relation is headed by the complement of the copular verb, which can be an adjective or a noun.

```sdparse
Ai balconi si affacciano donne/NOUN anziane.
nsubj(affacciano, donne)
```
```sdparse
Chi/PRON ha ucciso l'ingegner Reali?
nsubj(ucciso, Chi)
```
```sdparse
La situazione arbitrale è pessima/ADJ.
nsubj(pessima, situazione)
cop(pessima, è)
```
```sdparse
Questa ricchezza è tutta apparenza/NOUN.
nsubj(apparenza, ricchezza)
cop(apparenza, è)
```

The <code>nsubj</code> role is only applied to semantic arguments of a predicate. When there is an empty argument in a grammatical subject position (sometimes called a pleonastic or expletive), it is labeled as [`expl`](https://universaldependencies.org/languages/it/dep/expl) or better [`expl:impers`](https://universaldependencies.org/languages/it/dep/expl-impers)

```sdparse
Si può procedere .
expl:impers(procedere, Si)
```

**NB**
Note that when the verb is used in the passive voice the nominal syntactic subject is marked with the subtype [`nsubj:pass`](https://universaldependencies.org/languages/it/dep/nsubj-pass).
When the subject is clausal, it's preferable to use other specialized relations ([`csubj`](https://universaldependencies.org/languages/it/dep/csubj) or its subtype [`csubj:pass`](https://universaldependencies.org/languages/it/dep/csubj-pass)).

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 309 words</summary>

*Shortdef: nominal subject* · [Open original page](/languages/pt/dep/nsubj)

A nominal subject (`nsubj`) is a nominal which is the syntactic subject and the proto-agent of a clause.
That is, it is in the position that passes typical grammatical test for subjecthood, and this argument is the more agentive,
the do-er, or the proto-agent of the clause.
(See [`csubj`](https://universaldependencies.org/languages/pt/dep/csubj) for when the subject is clausal. See `nsubjpass` and `csubjpass` for when the subject is not
the proto-agent argument due to valence changing operations.) This nominal may be headed by a noun,
or it may be a pronoun or relative pronoun, or in ellipsis contexts, other things such as an adjective.

```sdparse
Euler fez mais duas jogadas .
nsubj(fez, Euler)
```

<<!- The `nsubj` role is only applied to semantic arguments of a predicate.
When there is an empty argument in a grammatical subject position (sometimes called a pleonastic or expletive),
it is labeled as [`expl`](https://universaldependencies.org/languages/pt/dep/expl). If there is then a displaced subject
in the clause, as in the English existential _there_ construction, it will be labeled as `nsubj`.) -->

The governor of the `nsubj` relation might not always be a verb: when
the verb is a copular verb, the root of the clause is the complement
of the copular verb, which can be an adjective or noun, including a noun marked by a preposition,
as in the examples below.



```sdparse
o tom já é outro .
nsubj(outro, tom)
```

Note that when the subject appears after the verb, it is still tagged as `nsubj`.

```sdparse
É um povo apaixonado , o povo basco .
nsubj(povo-3, povo-7)
```

Note that complex subjects are treated as conjunctions and only the first element of the conjunction holds the `nsubj` relation.

```sdparse
O Grupo Champalimaud, a Petrogal, a TAP, a Marconi, são algumas das que mais investiram.
nsubj(algumas, Grupo)
conj(Grupo, Petrogal)
conj(Grupo, TAP)
conj(Grupo, Marconi)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 33 words</summary>

*Shortdef: nominal subject* · [Open original page](/languages/ro/dep/nsubj)

A nominal subject is a nominal phrase which is the syntactic subject of a clause.

```sdparse
El citește . \n He reads .
nsubj(citește, El)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 378 words</summary>

*Shortdef: nominal subject* · [Open original page](/languages/fro/dep/nsubj)

A nominal subject (`nsubj`) is a nominal phrase which is the syntactic subject of a clause. (See [`csubj`](https://universaldependencies.org/languages/fro/dep/csubj) for when the subject is clausal.)
When there is an empty argument in a grammatical subject position (expletive), it is labeled as `expl`.

```conllu
**visual-style 7 6 nsubj	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	Messe	_	NOUN	NOMcom	_	7	obj	_	_
2	e	_	CCONJ	CONcoo	_	3	cc	_	_
3	matines	_	NOUN	NOMcom	_	1	conj	_	_
4	ad	_	VERB	VERcjg	_	7	aux	_	_
5	li	_	DET	DETdef	_	6	det	_	_
6	reis	_	NOUN	NOMcom	_	7	nsubj	_	_
7	escultet	_	VERB	VERppe	_	0	root	_	_

```


The governor of the nsubj relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb, which can be an adjective or noun, including a noun marked by a preposition, as in the examples below.

```conllu
**visual-style 3 1 nsubj	color:blue**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	Nicolete	_	PROPN	NOMpro	_	3	nsubj	_	_
2	est	_	VERB	VERcjg	_	3	cop	_	_
3	cointe	_	ADJ	ADJqua	_	0	root	_	_
4	et	_	CCONJ	CONcoo	_	5	cc	_	_
5	gaie	_	ADJ	ADJqua	_	3	conj	_	_

```


Note that in Old French, `nsubj` is not always expressed.

```conllu
1	Mais	_	CCONJ	CONcoo	_	2	cc:nc	_	_
2	prendés	_	VERB	VERcjg	_	0	root	_	_
3	le	_	DET	DETdef	_	4	det	_	_
4	fille	_	NOUN	NOMcom	_	2	obj	_	_
5	a	_	ADP	PRE	_	7	case	_	_
6	un	_	DET	DETndf	_	7	det	_	_
7	roi	_	NOUN	NOMcom	_	4	nmod	_	_
8	u	_	CCONJ	CONcoo	_	11	cc	_	_
9	a	_	ADP	PRE	_	11	case	_	_
10	un	_	DET	DETndf	_	11	det	_	_
11	conte	_	NOUN	NOMcom	_	7	conj	_	_

```

</details>

</details>
