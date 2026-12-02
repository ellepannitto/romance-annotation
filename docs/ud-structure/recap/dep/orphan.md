# `orphan` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/orphan.html)

## UD General Definition

**`orphan`** — *orphan* ([UD General ↗](https://universaldependencies.org/u/dep/orphan.html))

> The 'orphan' relation is used in cases of head [ellipsis](http://universaldependencies.org/u/overview/specific-syntax.html#ellipsis) where simple promotion would result in an unnatural 
> and misleading dependency relation. The typical case is predicate ellipsis where one of the core arguments
> has to be promoted to clausal head.

**Documented in 5/14 curated varieties**: [`fr`](/languages/fr/dep/orphan), [`it`](/languages/it/dep/orphan), [`pt`](/languages/pt/dep/orphan), [`ro`](/languages/ro/dep/orphan), [`fro`](/languages/fro/dep/orphan)

No dedicated `dep/orphan.md` page in: `ca`, `es`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | remnant in ellipsis | 99 | 1 | [`fr/dep/orphan`](/languages/fr/dep/orphan) |
| **Italian** | `it` | Tier 1 | connecting orphaned arguments of elided predicate | 416 | 6 | [`it/dep/orphan`](/languages/it/dep/orphan) |
| **Portuguese** | `pt` | Tier 1 | orphaned dependent of a predicate attached to another orphan | 351 | 4 | [`pt/dep/orphan`](/languages/pt/dep/orphan) |
| **Romanian** | `ro` | Tier 1 | orphaned dependent of a predicate, attached to another orphan | 27 | 1 | [`ro/dep/orphan`](/languages/ro/dep/orphan) |
| **Old French** | `fro` | Tier 3 | remnant in ellipsis | 256 | 1 | [`fro/dep/orphan`](/languages/fro/dep/orphan) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/orphan.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/orphan.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 95 words</summary>

*Shortdef: remnant in ellipsis* · [Open original page](/languages/fr/dep/orphan)

The `orphan` relation is used to analyze cases of ellipsis where there is no function word that can be promoted to take the place of the elided content word.
For a full discussion of its use, see the universal dependency description (`u-dep/orphan`).

Currently this construction is not correctly annotated in the French treebank.

```sdparse
Marie a été à Paris et Miriam à Prague \n Marie went to Paris and Miriam to Prague
nsubj(été-3, Marie-1)
nmod(été-3, Paris-5)
case(Paris-5, à-4)
cc(été-3, et-6)
orphan(Marie-1, Miriam-7)
case(Prague-9, à-8)
orphan(Paris-5, Prague-9)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 410 words</summary>

*Shortdef: connecting orphaned arguments of elided predicate* · [Open original page](/languages/it/dep/orphan)

Ellipsis is a missing part of a sentence (such as a predicate or a nominal). This relation is used in
cases of head ellipsis where simple promotion would result in an unnatural and misleading
dependency relation.

If an ellipsis does not change the structure, it is not annotated.

If an ellipsis changes the structure, i.e., a word is omitted on which other words would depend, then
those dependent words inherit the syntactic function of the missing word.

If the omitted word is a nominal, its function is inherited by other words in the following priority
order: _amod > nummod > det > nmod > case_. Remaining words attach according to their usual
dependency relations.

```sdparse
Aš norėčiau oranžinių . \n I would-like some-orange-ones .
obj(norėčiau, oranžinių)
obj(would-like, some-orange-ones)
```

```sdparse
Mama slepiasi už stalo , sūnus slepiasi po . \n Mom is-hiding behind the-table , the-son is-hiding underneath .
obl(slepiasi, po)
obl(is-hiding, underneath)
```

If the main predicate is elided, we use simple promotion only if there is an [`aux`](https://universaldependencies.org/languages/it/dep/aux_),
[`aux:pass`](https://universaldependencies.org/languages/it/dep/aux-pass) or [`cop`](https://universaldependencies.org/languages/it/dep/cop).

```sdparse
Jis buvo jaunas , o ji nebuvo . \n He was young , and she was-not .
conj(jaunas, nebuvo)
nsubj(nebuvo, ji)
conj(young, was-not)
nsubj(was-not, she)
```

When the predicate is omitted but the sentence does not contain [`aux`](https://universaldependencies.org/languages/it/dep/aux_), [`aux:pass`](https://universaldependencies.org/languages/it/dep/aux-pass) or [`cop`](https://universaldependencies.org/languages/it/dep/cop), transferring the syntactic function of the predicate to
other words without using the `orphan` relation can appear unnatural. To show
syntactically that the dependency structure of the sentence is incomplete, the relation `orphan` is used. This indicates that a predicate was omitted in the sentence.
Words inherit the syntactic function of an omitted predicate according to the following priority
order: _nsubj / nsubj:pass > obj > iobj > obl / obl:arg > advmod > csubj / csubj:pass > xcomp >
ccomp > advcl > dislocated > vocative_. The relation `orphan` is used for words that
would normally be attached to the missing predicate.

```sdparse
Aš mėgstu šunis , o tu kates . \n I like dogs , and you cats .
conj(mėgstu, tu)
orphan(tu, kates)
conj(like, you)
orphan(you, cats)
```

```sdparse
Tomas nori dainuoti , o Ona šokti . \n Tom wants to-sing , and Ann to-dance .
conj(dainuoti, Ona)
orphan(Ona, šokti)
conj(to-sing, Ann)
orphan(Ann, to-dance)
```

```sdparse
Vieni moka brangiai , nes kiti pigiai . \n Some pay dearly , because others cheaply .
advcl(moka, kiti)
orphan(kiti, pigiai)
advcl(pay, others)
orphan(others, cheaply)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 350 words</summary>

*Shortdef: orphaned dependent of a predicate attached to another orphan* · [Open original page](/languages/pt/dep/orphan)

The `orphan` relation is used to provide a satisfactory treatment of
ellipsis (in the case of gapping and stripping, where a predicational
or verbal head gets elided).
To develop motivation, consider first a sentence without ellipsis:

```sdparse
Maria foi para Paris e Miriam foi para Praga
nsubj(foi-2, Maria-1)
root(root-0, foi-2)
nmod(foi-2, Paris-4)
case(Paris-4, para-3)
cc(foi-7, e-5)
nsubj(foi-7, Miriam-6)
conj(foi-2, foi-7)
case(Praga-9, para-8)
nmod(foi-7, Praga-9)
```

The question is then how to treat the sentence "Maria foi para Paris e
Miriam para Praga"

```sdparse
Maria foi para Paris e Miriam para Praga
nsubj(foi-2, Maria-1)
root(root-0, foi-2)
nmod(foi-2, Paris-4)
case(Paris-4, para-3)
case(Praga-8, para-7)
```

One option would be to pretend that there is an empty verb and to have
the final elements be dependents of it: *Maria foi para Paris e Miriam
∅ para Praga*. This analysis has some appeal but also has some
problems and at any rate stops the basic dependency graph from being
simply a tree of dependencies over the words of a sentence. A second
option is to simply promote the final elements and to have them as
dependents of the main verb of the sentence (*foi-2*) or of
*root-0*. But then (in general) one loses the ability to successfully
reconstruct the correct predicate-argument structure of the sentence
from the basic dependency representation.

In UD v2, the enhanced dependency representation uses empty nodes to
represent the elided predicates. In the basic representation, one
orphaned dependent is promoted as the head and it attaches to the
parent of the elided predicate, using its relation. The other orphans
are attached to the promoted orphan via the `orphan` relation. So, for this example, we have:

```sdparse
Maria foi para Paris e Miriam para Praga
nsubj(foi-2, Maria-1)
root(root-0, foi-2)
nmod(foi-2, Paris-4)
case(Paris-4, para-3)
conj(Maria-1, Miriam-6)
cc(Miriam-6, e-5)
orphan(Miriam-6, Praga-8)
case(Praga-8, para-7)
```

In VP-ellipsis, we keep the auxiliary as the head, as shown below:

```sdparse
João vai ganhar ouro e Maria vai também
nsubj(ganhar-3, João-1)
aux(ganhar-3, vai-2)
obj(ganhar-3, ouro-4)
conj(ganhar-3, vai-7)
cc(vai-7, e-5)
nsubj(vai-7, Maria-6)
advmod(vai-7, também-8)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 29 words</summary>

*Shortdef: orphaned dependent of a predicate, attached to another orphan* · [Open original page](/languages/ro/dep/orphan)

```sdparse
Dan a desenat o casă , iar Maria un copac .
orphan(Maria, copac)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 247 words</summary>

*Shortdef: remnant in ellipsis* · [Open original page](/languages/fro/dep/orphan)

The `orphan` relation is used in cases of head ellipsis where simple promotion would result in unnatural and misleading dependency relation. The typical case is predicate ellipsis where one of the core arguments have to be promoted to clausal head.

```conllu
**visual-style 15 16 orphan	color:blue**
**visual-style 16	bgColor:blue**
**visual-style 16	fgColor:white**
**visual-style 15	bgColor:blue**
**visual-style 15	fgColor:white**
1	Il	_	PRON	PROimp	_	2	expl	_	_
2	avint	_	VERB	VERcjg	_	0	root	_	_
3	en	_	ADP	PRE	_	5	case	_	_
4	ichel	_	DET	DETdem	_	5	det	_	_
5	tans	_	NOUN	NOMcom	_	2	obl	_	_
6	que	_	PRON	PROrel	_	11	mark	_	_
7	li	_	DET	DETdef	_	8	det	_	_
8	papes	_	NOUN	NOMcom	_	11	nsubj	_	_
9	Innocens	_	PROPN	NOMpro	_	8	flat	_	_
10	estoit	_	VERB	VERcjg	_	11	cop	_	_
11	apostoiles	_	NOUN	NOMcom	_	2	advcl	_	_
12	de	_	ADP	PRE	_	13	case	_	_
13	Roume	_	PROPN	NOMpro	_	11	nmod	_	_
14	et	_	CCONJ	CONcoo	_	15	cc	_	_
15	Phelippes	_	PROPN	NOMpro	_	11	conj	_	_
16	rois	_	NOUN	NOMcom	_	15	orphan	_	_
17	de	_	ADP	PRE	_	18	case	_	_
18	Franche	_	PROPN	NOMpro	_	16	nmod	_	_

```

</details>

</details>
