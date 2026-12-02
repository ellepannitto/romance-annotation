# `ccomp` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/ccomp.html)

## UD General Definition

**`ccomp`** — *clausal complement* ([UD General ↗](https://universaldependencies.org/u/dep/ccomp.html))

> A clausal complement of a verb or adjective is a dependent clause 
> which is a core argument. That is, it functions like an object of the verb, or
> adjective.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/ccomp), [`fr`](/languages/fr/dep/ccomp), [`it`](/languages/it/dep/ccomp), [`pt`](/languages/pt/dep/ccomp), [`ro`](/languages/ro/dep/ccomp), [`fro`](/languages/fro/dep/ccomp)

No dedicated `dep/ccomp.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | clausal complement | 57 | 1 | [`es/dep/ccomp`](/languages/es/dep/ccomp) |
| **French** | `fr` | Tier 1 | clausal complement | 139 | 3 | [`fr/dep/ccomp`](/languages/fr/dep/ccomp) |
| **Italian** | `it` | Tier 1 | clausal complement | 362 | 13 | [`it/dep/ccomp`](/languages/it/dep/ccomp) |
| **Portuguese** | `pt` | Tier 1 | clausal complement | 296 | 6 | [`pt/dep/ccomp`](/languages/pt/dep/ccomp) |
| **Romanian** | `ro` | Tier 1 | clausal complement | 130 | 3 | [`ro/dep/ccomp`](/languages/ro/dep/ccomp) |
| **Old French** | `fro` | Tier 3 | clausal complement | 341 | 1 | [`fro/dep/ccomp`](/languages/fro/dep/ccomp) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/ccomp.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/ccomp.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 52 words</summary>

*Shortdef: clausal complement* · [Open original page](/languages/es/dep/ccomp)

A clausal complement of a verb or adjective is a dependent clause with an internal subject (perhaps implicit) which functions like an object of the verb, or adjective.

```sdparse
Explícame que estás haciendo . \n Explain me what you are doing .
ccomp(Explícame, haciendo)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 132 words</summary>

*Shortdef: clausal complement* · [Open original page](/languages/fr/dep/ccomp)

A clausal complement of a verb or adjective is a dependent clause (which is a core argument) where the subject is not determined by obligatory control, either because the clause has its own overt subject or because the subject is arbitrary or determined anaphorically.
This contrasts with the [`xcomp`](https://universaldependencies.org/languages/fr/dep/xcomp) relation, which is used for clausal complements with obligatory control.

```sdparse
Il dit que tu aimes nager \n He says that you like to swim
ccomp(dit, aimes)
```

```sdparse
Je suis certain qu'il l'a fait \n I am certain that he did it
ccomp(certain, fait)
```

```sdparse
on ne peut pas exclure qu' il y ait quelque chose de grave \n it cannot be ruled out that there is something serious
ccomp(exclure, ait)
mark(ait, qu')
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 345 words</summary>

*Shortdef: clausal complement* · [Open original page](/languages/it/dep/ccomp)

A clausal complement (<code>ccomp</code>) of a verb or a verbal predicate is a dependent clause which is a core argument. In a clausal complement the subject is not determined by obligatory control, either because the clause has its own overt subject or because the subject is arbitrary or determined anaphorically. Such clausal complements can have the following structures: 

* finite clausal complement of verbal head

```sdparse
Le ha detto/VERB che il rapimento era avvenuto/VERB a scopo di furto
ccomp(detto, avvenuto)
nsubj(avvenuto, rapimento)
mark(avvenuto, che)
```
```sdparse
Non so se/VERB qualche agenzia organizza/VERB viaggi
ccomp(so, organizza)
nsubj(organizza, agenzia)
mark(organizza, se)
```
```sdparse
zio Adelio avrebbe preferito/VERB studiassero/VERB in Italia
ccomp(preferito, studiassero)
aux(preferito, avrebbe)
nsubj(preferito, zio)
```
```sdparse
Dimmi/VERB dove si trova/VERB la compagnia DuPont .
ccomp(Dimmi, trova)
nsubj(trova, compagnia)
```

* finite clausal complement of adjectival head (as part of a verbal predicate)

```sdparse
era sicuro/ADJ che non ci fossero/VERB pericoli
ccomp(sicuro, fossero)
mark(fossero, che)
nsubj(fossero, pericoli)
```
```sdparse
Sono convinto/ADJ che la storia di Moretti sia segnata/VERB da le sue origini romane .
ccomp(convinto, segnata)
aux:pass(segnata, sia)
nsubj:pass(segnata, storia)
```
```sdparse
Certo che possiedo delle prove .
ccomp(Certo, possiedo)
```

* infinite clausal complement of verbal head

```sdparse
bisogna/VERB avviare/VERB[VerbForm=Inf] un dialogo
ccomp(bisogna, avviare)
obj(avviare, dialogo)
```
```sdparse
si fa/VERB per dire/VERB[VerbForm=Inf]
ccomp(fa, dire)
mark(dire, per)
```
```sdparse
Mi fecero pagare/VERB[VerbForm=Inf] per liberare/VERB[VerbForm=Inf] due ostaggi .
ccomp(fecero, pagare)
iobj(fecero, Mi)
advcl(pagare, liberare)
```

* infinite clausal complement of *essere*. In this case, the copula is treated as a head

```sdparse
il problema allora non è domandar/VERB[VerbForm=Inf] si
ccomp(è, domandar)
expl(domandar, si)
neg(è, non)
```
```sdparse
La differenza è che Tudjman ha sempre giocato/VERB di rimessa .
nsubj(è, differenza)
ccomp(è, giocato)
nsubj(giocato, Tudjman)
aux(giocato, ha)
```
```sdparse
C' era sempre Franca a risolvere/VERB[VerbForm=Inf] i problemi .
ccomp(era, risolvere)
nsubj(era, Franca)
mark(risolvere, a)
```

**NB** Note that if the subject of the clausal complement is controlled (that is, it is the same as the higher subject, object or indirect object, with no other possible interpretation) the appropriate relation is [`xcomp`](https://universaldependencies.org/languages/it/dep/xcomp).

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 286 words</summary>

*Shortdef: clausal complement* · [Open original page](/languages/pt/dep/ccomp)

A clausal complement of a verb or adjective is a dependent clause
which is a core argument. That is, it functions like an object of the
verb, or adjective.

```sdparse
o PMDB vai procurar os presidentes
ccomp(vai, procurar)
```

```sdparse
Agora imagina que é chegado o momento.
ccomp(imagina, chegado)
```

Such clausal complements may be finite or nonfinite. However, if the
subject of the clausal complement is controlled (that is, must be the
same as the higher subject or object, with no other possible
interpretation) the appropriate relation is [`xcomp`](https://universaldependencies.org/languages/pt/dep/xcomp).

```sdparse
The boss said to start digging
ccomp(said, start)
mark(start, to)
```

```sdparse
We started digging
xcomp(started, digging)
```

The key difference here is that, while it is possible to interpret the first
sentence to mean that the boss will not be doing any digging, in the second
sentence it is clear that the subject of __digging__ can only be __we__. This is
what distinguishes `ccomp` and `xcomp`.

Additionally, `ccomp` is used with copulas.

```sdparse
The important thing is to keep calm.
ccomp(is, keep)
```

```sdparse
The problem is that this has never been tried .
ccomp(is, tried)
```

(In these cases, the copula is treated as a head. This is a somewhat
inconsistent and ugly feature of the current UD. An alternative
solution was adopted for this case in the Turku TDT. It may be worth
considering adopting it in a revision of UD.)

_Note:_ In earlier versions of SD/USD, complement clauses with nouns
like *fact* or *report* were also analyzed as `ccomp`.  However, we
now analyze them as [`acl`](https://universaldependencies.org/languages/pt/dep/acl). Hence, `ccomp` does not appear in
nominals.  This makes sense, since nominals normally do not take core
arguments.

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 123 words</summary>

*Shortdef: clausal complement* · [Open original page](/languages/ro/dep/ccomp)

A clausal complement of a verb or adjective is a dependent clause which is a core argument. That is, it functions like an object of the verb, or adjective.
Such clausal complements may be finite or nonfinite.

```sdparse
Înțeleg că ești obosit . \n Understand-I that are-you tired .
ccomp(Înțeleg, obosit)
```

```sdparse
Noi putem schia . \n We can ski .
ccomp(putem, schia)
```

The clausal predicative of the copula verb `a fi` is also analysed as ccomp. NB: This is the only case when the copula verb `a fi` is treated as a head.

```sdparse
ROOT Noi suntem cum ne știi . \n We are how us know-you .
root(ROOT, suntem)
ccomp(suntem, știi)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 326 words</summary>

*Shortdef: clausal complement* · [Open original page](/languages/fro/dep/ccomp)

`ccomp`, is a clausal complement of a verb or adjective, and is a dependent clause which is a core argument. That is, it functions like an object of the verb, or adjective. Such clausal complements may be finite or nonfinite. 

```conllu
**visual-style 3 6 ccomp	color:blue**
**visual-style 6 13 ccomp	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 13	bgColor:blue**
**visual-style 13	fgColor:white**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
1	car	_	CCONJ	CONcoo	_	3	cc:nc	_	_
2	je	_	PRON	PROper	_	3	nsubj	_	_
3	voil	_	VERB	VERcjg	_	0	root	_	_
4	que	_	SCONJ	CONsub	_	6	mark	_	_
5	vos	_	PRON	PROper	_	6	nsubj	_	_
6	sachiez	_	VERB	VERcjg	_	3	ccomp	_	_
7	qu'	_	SCONJ	CONsub	_	13	mark	_	_
8	en	_	ADP	PRE	_	10	case	_	_
9	cest	_	DET	DETdem	_	10	det	_	_
10	jor	_	NOUN	NOMcom	_	13	obl	_	_
11	d'	_	ADP	PRE	_	12	case	_	_
12	ui	_	ADV	ADVgen	_	10	advmod	_	_
13	comenceront	_	VERB	VERcjg	_	6	ccomp	_	_
14	les	_	DET	DETdef	_	16	det	_	_
15	granz	_	ADJ	ADJqua	_	16	amod	_	_
16	aventures	_	NOUN	NOMcom	_	13	nsubj	_	_
17	et	_	CCONJ	CONcoo	_	20	cc	_	_
18	les	_	DET	DETdef	_	20	det	_	_
19	granz	_	ADJ	ADJqua	_	20	amod	_	_
20	merveilles	_	NOUN	NOMcom	_	16	conj	_	_
21	dou	_	ADP	PRE.DETdef	_	23	case:det	_	_
22	saint	_	ADJ	ADJqua	_	23	amod	_	_
23	Graal	_	PROPN	NOMpro	_	20	nmod	_	_

```

However, if the clausal complement has no subject, the appropriate relation is `xcomp`.

</details>

</details>
