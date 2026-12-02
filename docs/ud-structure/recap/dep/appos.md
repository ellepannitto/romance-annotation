# `appos` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/appos.html)

## UD General Definition

**`appos`** — *appositional modifier* ([UD General ↗](https://universaldependencies.org/u/dep/appos.html))

> An appositional modifier of a noun is a nominal immediately following
> the first noun that serves to define, modify, name, or describe that noun. It includes
> parenthesized examples, as well as defining abbreviations in one of
> these structures.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q15-mwe-and-divergent-relations">15. MWEs &amp; inconsistently used relations (fixed, flat, compound, appos, list, dislocated)</a></li></ul></div>

**Documented in 5/14 curated varieties**: [`fr`](/languages/fr/dep/appos), [`it`](/languages/it/dep/appos), [`pt`](/languages/pt/dep/appos), [`ro`](/languages/ro/dep/appos), [`fro`](/languages/fro/dep/appos)

No dedicated `dep/appos.md` page in: `ca`, `es`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | appositional modifier | 94 | 3 | [`fr/dep/appos`](/languages/fr/dep/appos) |
| **Italian** | `it` | Tier 1 | appositional modifier | 145 | 5 | [`it/dep/appos`](/languages/it/dep/appos) |
| **Portuguese** | `pt` | Tier 1 | appositional modifier | 254 | 6 | [`pt/dep/appos`](/languages/pt/dep/appos) |
| **Romanian** | `ro` | Tier 1 | appositional modifier | 257 | 7 | [`ro/dep/appos`](/languages/ro/dep/appos) |
| **Old French** | `fro` | Tier 3 | appositional modifier | 451 | 3 | [`fro/dep/appos`](/languages/fro/dep/appos) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/appos.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/appos.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 87 words</summary>

*Shortdef: appositional modifier* · [Open original page](/languages/fr/dep/appos)

An appositional modifier of a noun is a nominal immediately following the first noun that serves to define or modify that noun.
It includes parenthesized examples, as well as defining abbreviations in one of these structures.

```sdparse
Sam , mon frère , est arrivé \n Sam , my brother , arrived
appos(Sam, frère)
```

```sdparse
Appelation d'origine contrôlée  ( AOC )
appos(Appelation, AOC)
```

In **UD_French-Spoken**, two relations are used: `appos` and [`nmod:appos`](https://universaldependencies.org/languages/fr/dep/nmod-appos).

```sdparse
la place Voltaire
nmod:appos(place, Voltaire)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 136 words</summary>

*Shortdef: appositional modifier* · [Open original page](/languages/it/dep/appos)

An appositional modifier of a noun is a nominal immediately following the first noun that serves to define or modify that noun. It includes parenthesized examples, as well as defining abbreviations.

```sdparse
una società italo libica , la Gatoil
appos(società, Gatoil)
```
```sdparse
la ragazza , figlia dei custodi del caseggiato dove abita
appos(ragazza, figlia)
```
```sdparse
" Mondo Giusto " , una organizzazione non governativa
appos(Mondo, organizzazione)
```
```sdparse
una giovane turista , Tiziana Amone di 20 anni
appos(turista, Tiziana)
```

In case of more than one appositive nominal, all nouns should be marked as modifying the first noun, rather than being chained:

```sdparse
due ordigni , il primo destinato a Hiroshima ; il secondo , tre giorni dopo , a Nagasaki .
appos(ordigni, primo)
appos(ordigni, secondo)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 244 words</summary>

*Shortdef: appositional modifier* · [Open original page](/languages/pt/dep/appos)

An appositional modifier of a noun is a nominal immediately following
the first noun that serves to define or modify that noun (aposto). It
includes parenthesized examples, as well as defining abbreviations in
one of these structures. This relation is universal.

```sdparse
O modelo Lx 810, da Epson, é vendido em Miami por US$ 178.
appos(modelo, Lx 810)
nmod(modelo, Epson)
```

```sdparse
O Applause, um sedã quatro portas, com motor 1.6, é o carro mais caro da Daihatsu.
appos(Applause, sedã)
```

```sdparse
O nome oficial do projeto é Depse 1 (Deep Space Program Science Experiment).
appos(Depse 1, Deep Space Program Science Experiment)
```

In case of more than one appositive nominal, all nouns should be
marked as modifying the first noun, rather than being chained:

```sdparse
Para o terceiro réu, Alexandre Cardoso , 21 , o "Topeira" , o juiz determinou uma pena de 20 anos .
appos(réu, Alexandre Cardoso)
appos(réu, 21)
appos(réu, Topeira)
```

Note however that nested apposition cannot be completely excluded. It
may occur in combination with coordination:

```sdparse
Você pode escolher entre quatro matérias : língua ( alemão ou francês) , economia , tecnologia e arte .
appos(matérias, língua)
conj(língua, economia)
conj(língua, tecnologia)
conj(língua, arte)
cc(língua, e)
appos(língua, alemão)
conj(alemão, francês)
cc(alemão, ou)
```

*appos* is also used to link key-value pairs in addresses, signatures,
etc. (see also the [`list`](https://universaldependencies.org/languages/pt/dep/list) label):

```sdparse
Steve Jones Fone: 555-9814 Email: jones@abc.edf
appos(Fone, 555-9814)
appos(Email, jones@abc.edf)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 246 words</summary>

*Shortdef: appositional modifier* · [Open original page](/languages/ro/dep/appos)

An appositional modifier serves to identify its head in a different way. This relation is usually established between noun phrases.

```sdparse
Am plecat cu Alexandru , vărul meu . \n Have-I left with Alexandru , cousin-the my .
appos(Alexandru, vărul)
```

However, other parts of speech and even clauses can also be involved in the relation:

```sdparse
Gustul fructului era ciudat , adică dulce-amărui . \n  . Taste-the fruit-the-of was strange , that_is sweet-bitter .
appos(ciudat, dulce-amărui)
```

```sdparse
Ne-am întâlnit aici , unde am stabilit . \n Us-have met here , where have-we established .
appos(aici, stabilit)
```

The apposition can be introduced by an adverb (e.g. 'adică', 'anume', 'respectiv', 'alias', etc.), which is analysed as a 'mark' for the apposotion:

```sdparse
A reușind muncind , adică asudând . \n Has succeeded working , that_is sweating .
appos(muncind, asudând)
mark(asudând, adică)
```

It includes parenthesized examples, as well as defining abbreviations in one of these structures.

```sdparse
Venerabilul ( adică eu ) merge diseară la întrunire . \n Honorable-the ( that_is I ) goes tonight at meeting.
appos(Venerabilul, eu)
```

```sdparse
Banca Comercială Română ( BCR ) \n Bank-the Commercial Romanian ( BCR )
appos(Banca, BCR)
```

'appos' is also used to link key-value pairs in addresses, signatures, etc.:

```sdparse
Ana Ionescu , Str Rozelor , tel : 0245.756.547 , email : ana@yahoo.com
name(Ana, Ionescu)
list(Ana, Str)
appos(Str, Rozelor)
list(Ana, tel)
appos(tel, 0245.756.547)
list(Ana, email)
appos(email, ana@yahoo.com)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 424 words</summary>

*Shortdef: appositional modifier* · [Open original page](/languages/fro/dep/appos)

An `appos` (appositional modifier) of a noun is a nominal following the first noun that serves to define, modify, name, or describe that noun.

```conllu
**visual-style 2 4 appos	color:blue**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
1	Sire	_	NOUN	NOMcom	_	6	vocative	_	_
2	Andromes	_	PROPN	NOMpro	_	6	nsubj	_	_
3	li	_	DET	DETdef	_	4	det	_	_
4	empereres	_	NOUN	NOMcom	_	2	appos	_	_
5	est	_	VERB	VERcjg	_	6	cop	_	_
6	muchiés	_	VERB	VERppe	_	0	root	_	_
7	chaiens	_	ADV	ADVgen	_	6	advmod	_	_

```

Titles/honorifics are analyzed using the `flat`, if a title is before a proper name :

```conllu
**visual-style 3 4 flat	color:blue**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	et	_	CCONJ	CONcoo	_	5	cc:nc	_	_
2	mes	_	DET	DETpos	_	3	det	_	_
3	sires	_	NOUN	NOMcom	_	5	nsubj	_	_
4	Keus	_	PROPN	NOMpro	_	3	flat	_	_
5	dist	_	VERB	VERcjg	_	0	root	_	_
6	au	_	ADP	PRE.DETdef	_	7	case:det	_	_
7	roi	_	NOUN	NOMcom	_	5	obl	_	_

```


Titles/honorifics are considered `appos`, if the title is a modifier of a proper name.


```conllu
**visual-style 6 7 flat	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
**visual-style 11 13 appos	color:blue**
**visual-style 11	bgColor:blue**
**visual-style 11	fgColor:white**
**visual-style 13	bgColor:blue**
**visual-style 13	fgColor:white**
1	Adont	_	ADV	ADVgen	_	4	advmod	_	_
2	si	_	ADV	ADVgen	_	4	advmod	_	_
3	fu	_	VERB	VERcjg	_	4	cop	_	_
4	croisiés	_	VERB	VERppe	_	0	root	_	_
5	li	_	DET	DETdef	_	6	det	_	_
6	cuens	_	NOUN	NOMcom	_	4	nsubj	_	_
7	Thiebaus	_	PROPN	NOMpro	_	6	flat	_	_
8	de	_	ADP	PRE	_	7	flat	_	_
9	Champaingne	_	PROPN	NOMpro	_	7	flat	_	_
10	et	_	CCONJ	CONcoo	_	11	cc	_	_
11	Bauduins	_	PROPN	NOMpro	_	6	conj	_	_
12	li	_	DET	DETdef	_	13	det	_	_
13	cuens	_	NOUN	NOMcom	_	11	appos	_	_
14	de	_	ADP	PRE	_	15	case	_	_
15	Flandres	_	PROPN	NOMpro	_	13	nmod	_	_

```

</details>

</details>
