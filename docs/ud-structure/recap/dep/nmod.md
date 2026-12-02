# `nmod` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/nmod.html)

## UD General Definition

**`nmod`** — *nominal modifier* ([UD General ↗](https://universaldependencies.org/u/dep/nmod.html))

> The `nmod` relation is used for a nominal dependent of another nominal, except in cases where the dependent modifies a predication. (A nominal is any expression headed by a word tagged `NOUN`, `PRON` or `PROPN`, or some elliptical version of such an expression.)

**Documented in 5/14 curated varieties**: [`fr`](/languages/fr/dep/nmod), [`it`](/languages/it/dep/nmod), [`pt`](/languages/pt/dep/nmod), [`ro`](/languages/ro/dep/nmod), [`fro`](/languages/fro/dep/nmod)

No dedicated `dep/nmod.md` page in: `ca`, `es`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | nominal modifier | 137 | 4 | [`fr/dep/nmod`](/languages/fr/dep/nmod) |
| **Italian** | `it` | Tier 1 | nominal modifier | 125 | 5 | [`it/dep/nmod`](/languages/it/dep/nmod) |
| **Portuguese** | `pt` | Tier 1 | nominal modifier | 46 | 1 | [`pt/dep/nmod`](/languages/pt/dep/nmod) |
| **Romanian** | `ro` | Tier 1 | nominal modifier of a nominal | 57 | 1 | [`ro/dep/nmod`](/languages/ro/dep/nmod) |
| **Old French** | `fro` | Tier 3 | nominal modifier | 309 | 2 | [`fro/dep/nmod`](/languages/fro/dep/nmod) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/nmod.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/nmod.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 129 words</summary>

*Shortdef: nominal modifier* · [Open original page](/languages/fr/dep/nmod)

The `nmod` relation is used for nominal modifiers of nouns or noun phrases.

```sdparse
Le résultat de la course \n The result of the race
nmod(résultat, course)
case(course, de)
```

```sdparse
Maman prend bien soin de ses enfants \n Mother takes good care of her children
nmod(soin, enfants)
case(enfants, de)
```

Here are some examples from **UD_French-Spoken**:

```sdparse
il est à l' opéra de Vienne \n he is at the opera of Vienna
nmod(opéra,Vienne)
case(Vienne,de)
```

```sdparse
c'est un virus qui a fait le tour du monde \n it's a virus which went around the world
nmod(tour,monde)
case(monde,du)
```

N.B.: Apart from the usual `nmod` relation, **UD_French-Spoken** also uses the [`nmod:appos`](https://universaldependencies.org/languages/fr/dep/nmod-appos) relation for nominal modifiers which are not introduced by a preposition.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 116 words</summary>

*Shortdef: nominal modifier* · [Open original page](/languages/it/dep/nmod)

The <code>nmod</code> relation is used for nominal modifiers that depend on another noun or noun phrase and functionally corresponds to an attribute, or genitive complement. 
```sdparse
Vi sono migliaia di casi di questo genere . 
nmod(migliaia, casi)
nmod(casi, genere)
```

From **v2**, nominal modifiers that depend on a verb, adverb or adjective are covered by the new [`obl`](https://universaldependencies.org/languages/it/dep/obl):

```sdparse
Da il '93 dirige il Festival di Taormina 
obl(dirige, '93)
nmod(Festival, Taormina)
```

```sdparse
Lei ha la tipica camminata da spia 
nmod(camminata, spia)
```

```sdparse
Irene venga a lezione di tolleranza 
obl(venga, lezione)
nmod(lezione, tolleranza)
```

```sdparse
Trascorrevo i giorni su una sedia a rotelle 
obl(Trascorrevo, sedia)
nmod(sedia, rotelle)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 41 words</summary>

*Shortdef: nominal modifier* · [Open original page](/languages/pt/dep/nmod)

The `nmod` relation is used for nominal modifiers that depend
on another noun. It corresponds to an attribute, or genitive complement (the terms are less standardized here).

```sdparse
"PT no governo"
nmod(PT, governo)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 56 words</summary>

*Shortdef: nominal modifier of a nominal* · [Open original page](/languages/ro/dep/nmod)

The `nmod` relation is used for nominal modifiers. They depend on another noun;
if they depend on a predicate, the relation `obl` is used instead.

```sdparse
Prietena fetei o așteaptă la masă . \n Friend-the girl-the-genitive her waits at table .
nmod(Prietena, fetei)
obl(așteaptă, masă)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 293 words</summary>

*Shortdef: nominal modifier* · [Open original page](/languages/fro/dep/nmod)

The `nmod` relation is used for nominal dependents of another noun or noun phrase and functionally corresponds to an attribute, or genitive complement.
Nominal dependents of verbs, adjectives, and adverbs are covered by the [`obl`](https://universaldependencies.org/languages/fro/dep/obl) relation.

```conllu
**visual-style 9 11 nmod	color:blue**
**visual-style 11	bgColor:blue**
**visual-style 11	fgColor:white**
**visual-style 9	bgColor:blue**
**visual-style 9	fgColor:white**
1	É	_	CCONJ	CONcoo	_	2	cc:nc	_	_
2	vint	_	VERB	VERcjg	_	0	root	_	_
3	la	_	DET	DETdef	_	4	det	_	_
4	parole	_	NOUN	NOMcom	_	2	nsubj	_	_
5	Samuel	_	PROPN	NOMpro	_	4	nmod	_	_
6	par	_	ADP	PRE	_	9	case	_	_
7	tute	_	DET	DETind	_	9	det	_	_
8	la	_	DET	DETdef	_	9	det	_	_
9	terre	_	NOUN	NOMcom	_	2	obl	_	_
10	de	_	ADP	PRE	_	11	case	_	_
11	Israel	_	PROPN	NOMpro	_	9	nmod	_	_

```


In Old French, this relation is not always introduced by a preposition:

```conllu
**visual-style 6 7 nmod	color:blue**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
1	et	_	CCONJ	CONcoo	_	2	cc:nc	_	_
2	retorne	_	VERB	VERcjg	_	0	root	_	_
3	a	_	ADP	PRE	_	4	case	_	_
4	Galaad	_	PROPN	NOMpro	_	2	obl	_	_
5	le	_	DET	DETdef	_	6	det	_	_
6	filz	_	NOUN	NOMcom	_	4	appos	_	_
7	Lancelot	_	PROPN	NOMpro	_	6	nmod	_	_
8	del	_	ADP	PRE.DETdef	_	7	flat	_	_
9	Lac	_	NOUN	NOMcom	_	7	flat	_	_

```

</details>

</details>
