<!-- Editable language-specific texts for `dep/csubj` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: clausal subject* · [Open original page](/languages/es/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e., the subject is itself a clause. The governor of this relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb.

```sdparse
Le gusta comer tarde . \n He\/she likes to eat late .
csubj(gusta, comer)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:35 CET -->

## French (`fr`)

*Shortdef: clausal subject* · [Open original page](/languages/fr/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e., the subject is itself a clause.
The governor of this relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb.

```sdparse
Qu' il vienne m' embête . \n His coming bothers me.
csubj(embête, vienne)
```

```sdparse
créer des choses qui durent m'a paru être essentiel \n creating things that last seemed essential to me
csubj(paru, créer)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:35 CET -->

## Italian (`it`)

*Shortdef: clausal subject* · [Open original page](/languages/it/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e., the subject is itself a clause. The governor of this relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb. The dependent is the main lexical verb or other predicate of the subject clause. 

Examples:

```sdparse
È ora che il divario con l' uomo venga salvato
csubj(ora, salvato)
aux(salvato, venga)
```

```sdparse
È stato facile ricostruire le telefonate
csubj(facile, ricostruire)
aux(facile, È)
cop(facile, stato)
```

```sdparse
Sbarcare a l' aeroporto di Kinshasa è una vera e propria avventura
csubj(avventura, Sbarcare)
cop(avventura, è)
```

**NB** Note that when the clause is the subject of a passive clause (or more generally, any voice where the proto-agent argument does not become the subject of the clause), it should be tagged with the specialized subtype [`csubj:pass`](https://universaldependencies.org/languages/it/dep/csubj-pass). 

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:36 CET -->

## Portuguese (`pt`)

*Shortdef: clausal subject* · [Open original page](/languages/pt/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e.,
the subject is itself a clause.

```sdparse
Ir a uma feira livre serve de aula para os principiantes.
csubj(serve, Ir)
```

The governor of this relation might not always be a verb: when the
verb is a copular verb, the root of the clause is the complement of
the copular verb. The dependent is the main lexical verb or other
predicate of the subject clause.

```sdparse
É um equívoco reduzir a liberalização comercial ao neoliberalismo.
csubj(equívoco, reduzir)
```

```sdparse
é necessário alertar toda a sociedade.
csubj(necessário, alertar)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:36 CET -->

## Romanian (`ro`)

*Shortdef: clausal subject* · [Open original page](/languages/ro/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e., the subject is itself a clause.

```sdparse
Cine aleargă după doi iepuri nu prinde nici_unul . \n Who runs after two rabbits not catches none .
csubj(prinde, aleargă)
```

```sdparse
A greși e omenesc . \n To err is human .
csubj(omenesc, greși)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:36 CET -->

## Old French (`fro`)

*Shortdef: clausal subject* · [Open original page](/languages/fro/dep/csubj)

A clausal subject (`csubj`) is a clausal syntactic subject of a clause, i.e., the subject is itself a clause. 
The governor of this relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb. The dependent is the main lexical verb or other predicate of the subject clause. 

```conllu
**visual-style 10 7 csubj	color:blue**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
**visual-style 10	bgColor:blue**
**visual-style 10	fgColor:white**
1	Ki	_	PRON	PROrel	_	7	nsubj	_	_
2	or	_	ADV	ADVgen	_	7	advmod	_	_
3	ne	_	ADV	ADVneg	_	7	advmod	_	_
4	voelt	_	VERB	VERcjg	_	7	aux	_	_
5	a	_	ADP	PRE	_	6	case	_	_
6	mei	_	PRON	PROper	_	7	iobj	_	_
7	venir	_	VERB	VERinf	_	10	csubj	_	_
8	s'	_	PRON	PROper	_	10	expl	_	_
9	en	_	ADV	PROadv	_	10	obl	_	_
10	alt	_	VERB	VERcjg	_	0	root	_	_

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:35 CET -->
