# `conj` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/conj.html)

## UD General Definition

**`conj`** — *conjunct* ([UD General ↗](https://universaldependencies.org/u/dep/conj.html))

> A conjunct is the relation between two elements connected by a
> coordinating conjunction, such as _and, or,_ etc. Coordinate structures 
> are in principle symmetrical, but the first conjunction is by convention 
> treated as the parent (or “technical head”) of all subsequent coordinated clauses 
> via the `conj` relation.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/conj), [`fr`](/languages/fr/dep/conj), [`it`](/languages/it/dep/conj), [`pt`](/languages/pt/dep/conj), [`ro`](/languages/ro/dep/conj), [`fro`](/languages/fro/dep/conj)

No dedicated `dep/conj.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | conjunct | 70 | 1 | [`es/dep/conj`](/languages/es/dep/conj) |
| **French** | `fr` | Tier 1 | conjunct | 86 | 2 | [`fr/dep/conj`](/languages/fr/dep/conj) |
| **Italian** | `it` | Tier 1 | conjunct | 290 | 7 | [`it/dep/conj`](/languages/it/dep/conj) |
| **Portuguese** | `pt` | Tier 1 | conjunct | 188 | 4 | [`pt/dep/conj`](/languages/pt/dep/conj) |
| **Romanian** | `ro` | Tier 1 | conjunct | 107 | 2 | [`ro/dep/conj`](/languages/ro/dep/conj) |
| **Old French** | `fro` | Tier 3 | conjunct | 140 | 1 | [`fro/dep/conj`](/languages/fro/dep/conj) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/conj.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/conj.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 64 words</summary>

*Shortdef: conjunct* · [Open original page](/languages/es/dep/conj)

A conjunct is the relation between two elements connected by a coordinating conjunction, such as "y", "o", etc. We treat conjunctions asymmetrically: The head of the relation is the first conjunct and other conjunctions depend on it via the conj relation.

```sdparse
María es guapa y simpática . \n Maria is pretty and friendly .
conj(guapa, simpática)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 79 words</summary>

*Shortdef: conjunct* · [Open original page](/languages/fr/dep/conj)

The conjunct relation holds between coordinated elements.
We treat coordination asymmetrically:
The head of the relation is the first conjunct and other conjuncts depend on it via the `conj` relation.

```sdparse
1500 euros par an et par enfant \n 1500 euros per child and per year
conj(an, enfant)
```

```sdparse
Une seconde d' hésitation , d' inattention ou de retard  \n A second of hesitation, carelessness or delay
conj(hésitation, inattention)
conj(hésitation, retard)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 278 words</summary>

*Shortdef: conjunct* · [Open original page](/languages/it/dep/conj)

A conjunct is the relation between two elements connected by a coordinating conjunction, such as *e*, *o*, etc. The head of the relation is the first conjunct and all the other conjuncts depend on it via the <code>conj</code> relation. Here are some examples of the use of the conj relation.

* coordination with conjunctions

```sdparse
Siamo andati alla stazione Termini e lo abbiamo chiesto
cc(chiesto, e)
conj(andati, chiesto)
```
```sdparse
sparatorie e rapine
cc(rapine, e)
conj(sparatorie, rapine)
```
```sdparse
qua e là
cc(là, e)
conj(qua, là)
```

* Asyndetic coordination with omitted conjunction. Commas or other punctuation symbols delimit the conjuncts. 

```sdparse
Per il fratello di Luigi , la cognata , i nipoti
conj(fratello, cognata)
conj(fratello, nipoti)
punct(cognata, ,-6)
punct(nipoti, ,-9)
```
```sdparse
quanto gli piaceva , quanto ne era innamorato
conj(piaceva, innamorato)
aux(innamorato, era)
```

* mixed coordination. Note that in the example *ma* (but) coordinates two clauses, not syntagms; head and dependent of the [`conj`](https://universaldependencies.org/languages/it/dep/conj) relation are the main verbs of the clauses.

```sdparse
l' ho vista brutta , ma poi si è ripreso
conj(vista, ripreso)
punct(vista, , )
cc(ripreso, ma)
```

The dependent of the relation automatically inherits the syntactic relations of the head, unless they have different dependencies explicitly expressed. Here, for instance, the subject of the two verbs is the same (so *cominciare* inherits it from *lasciare*), but the direct object is different (so not inherited).

```sdparse
I tre avevano da poco lasciato la cima e stavano cominciando la discesa .
conj(lasciato, cominciando)
nsubj(lasciato, tre)
obj(lasciato, cima)
obj(cominciando, discesa)
cc(cominciando, e)
```
[conj:reform](conj-reform) is used in KIParla, a corpus of spoken Italian, for reformulations of an expression.

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 179 words</summary>

*Shortdef: conjunct* · [Open original page](/languages/pt/dep/conj)

A conjunct is the relation between two elements connected by a
coordinating conjunction, such as _e, ou, mas_ etc.  We treat
conjunctions asymmetrically: The head of the relation is the first
conjunct and all the other conjuncts depend on it via the `conj` relation.

```sdparse
Palmeiras e Corinthians treinam hoje
conj(Palmeiras, Corinthians)
```

```sdparse
Aqui era o quarto pobre , simples , limpo e acolhedor.
amod(quarto, pobre)
conj(pobre, simples)
conj(pobre, limpo)
conj(pobre, acolhedor)
cc(acolhedor, e)
```

Coordinate clauses are treated the same way as coordination of other constituent types:

```sdparse
Ronaldo tomou conhecimento da pesquisa e procurou Belluzzo.>
He came home , took a shower and immediately went to bed .
conj(tomou, procurou)
punct(tomou, .)
cc(procurou, e)
```

Coordination may be _asyndetic,_ which means that the coordinating conjunction is omitted.
Commas or other punctuation symbols will delimit the conjuncts in the typical case.


```sdparse
O tom familiar , coloquial , benigno de suas crônicas foi pouco a pouco vencendo as resistências do público .
conj(familiar, coloquial)
conj(familiar, benigno)
punct(coloquial, ,-4)
punct(benigno, ,-6)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 100 words</summary>

*Shortdef: conjunct* · [Open original page](/languages/ro/dep/conj)

A conjunct is the relation between two elements connected by a coordinating conjunction, such as and, or, etc. We treat conjunctions asymmetrically: the head of the relation is the first conjunct and all the other conjuncts depend on it via the conj relation.

```sdparse
Ion și Maria au sosit . \n John and Mary have arrived .
conj(Ion, Maria)
```

Coordinate clauses are treated the same way as coordination of other constituent types:

```sdparse
Ion a sosit , dar Maria întârzie . \n John has arrived , but Mary is_late .
conj(sosit, întârzie)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 129 words</summary>

*Shortdef: conjunct* · [Open original page](/languages/fro/dep/conj)

A `conj` is the relation between two elements connected by a coordinating conjunction.
The head of the relation is the first conjunct and all the other conjuncts depend on it via the conj relation.

```conllu
**visual-style 5 7 conj	color:blue**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
1	car	_	CCONJ	CONcoo	_	3	cc:nc	_	_
2	ilec	_	ADV	ADVgen	_	3	advmod	_	_
3	avré	_	VERB	VERcjg	_	0	root	_	_
4	je	_	PRON	PROper	_	3	nsubj	_	_
5	armes	_	NOUN	NOMcom	_	3	obj	_	_
6	et	_	CCONJ	CONcoo	_	7	cc	_	_
7	cheval	_	NOUN	NOMcom	_	5	conj	_	_

```

</details>

</details>
