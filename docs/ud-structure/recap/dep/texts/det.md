<!-- Editable language-specific texts for `dep/det` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: determiner* · [Open original page](/languages/es/dep/det)

This document is a stub for the language-specific documentation
for `det`.


```sdparse
Esta moneda está sucia . \n This coin is dirty .
dep(moneda, está)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:39 CET -->

## French (`fr`)

*Shortdef: determiner* · [Open original page](/languages/fr/dep/det)

A determiner is the relation between the head of a nominal phrase and its determiner.

```sdparse
Les fleurs sont magnifiques \n The flowers are beautiful
det(fleurs, Les)
```

```sdparse
Quel livre préfères-tu ? \n Which book do you prefer ?
det(livre, Quel)
```

```sdparse
donc la vigilance sera accrue à ce moment -là \n so there will be increased vigilance at that time
det(vigilance,la)
det(moment,ce)
```

Possessive determiners are marked as `det` in French (unlike the English data whet the [`nmod:poss`](https://universaldependencies.org/languages/fr/dep/nmod) relation is used):

```sdparse
Mon ami  \n My friend
det(ami, Mon)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:39 CET -->

## Italian (`it`)

*Shortdef: determiner* · [Open original page](/languages/it/dep/det)

The determiner relation holds between a nominal head and its determiner.  
The dependent of a determiner relation is always a word of POS <code>DET</code>. If a POS <code>DET</code> word appears before another determiner, then it is marked as [`det:predet`](https://universaldependencies.org/languages/it/dep/det-predet).

```sdparse
Alcune chiamate partirono da il Quirinale . 
det(chiamate, Alcune)
det(Quirinale, il)
```
```sdparse
E' finita la guerra ? 
det(guerra, la)
```
```sdparse
Casi di questo genere . 
det(genere, questo)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:40 CET -->

## Portuguese (`pt`)

*Shortdef: determiner* · [Open original page](/languages/pt/dep/det)

The relation determiner (`det`) holds between a nominal head and its
[determiner](u-pos/DET). Most commonly, a word of POS `DET` will have the relation `det` and vice versa. It is a universal relation.

```sdparse
Meu passado muito me orgulha
det(passado, meu)
```

```sdparse
Meu intuito é tentar entender que papel teve a imprensa nessa história.
det(intuito, meu)
det(impressa, a)
det(história, essa)
```

```sdparse
Outros três suspeitos estão foragidos.
det(suspeitos, outros)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:40 CET -->

## Romanian (`ro`)

*Shortdef: determiner* · [Open original page](/languages/ro/dep/det)

The relation determiner (`det`) holds between a nominal head and its determiner:

```sdparse
Am văzut un okapi . \n Have-I seen an okapi .
det(okapi, un)
```

```sdparse
Spune-i lui Ion . \n Tell-him the-Dative  John.
det(Ion, lui)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:40 CET -->

## Old French (`fro`)

*Shortdef: determiner* · [Open original page](/languages/fro/dep/det)

The relation determiner (`det`) holds between a nominal head and its determiner.

```conllu
**visual-style 3 2 det	color:blue**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	dist	_	VERB	VERcjg	_	0	root	_	_
2	li	_	DET	DETdef	_	3	det	_	_
3	hermites	_	NOUN	NOMcom	_	1	nsubj	_	_

```

These determiners can be possessive or demonstrative.

```conllu
**visual-style 2 1 det	color:blue**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
1	Son	_	DET	DETpos	_	2	det	_	_
2	forestier	_	NOUN	NOMcom	_	3	obj	_	_
3	apele	_	VERB	VERcjg	_	0	root	_	_
4	en	_	ADP	PRE	_	5	case	_	_
5	erre	_	NOUN	NOMcom	_	3	obl	_	_

```

In case of complex determiner, there are two `det` relations.

```conllu
**visual-style 3 2 det	color:blue**
**visual-style 3 1 det	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
1	Tut	_	DET	DETind	_	3	det	_	_
2	li	_	DET	DETdef	_	3	det	_	_
3	païs	_	NOUN	NOMcom	_	4	nsubj	_	_
4	en	_	ADV	PROadv	_	4	advmod	_	_
5	reluist	_	VERB	VERcjg	_	0	root	_	_

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:39 CET -->
