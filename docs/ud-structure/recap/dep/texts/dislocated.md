<!-- Editable language-specific texts for `dep/dislocated` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: dislocated elements* · [Open original page](/languages/es/dep/dislocated)

The `dislocated` relation is used for fronted or postposed elements that do not fulfill the usual core grammatical
relations of a sentence. These elements often appear to be in the periphery of the sentence, and may be separated
off with a comma intonation.

It is used for fronted elements that introduce the topic of a clause, as in the following example. The dislocated
element attaches to the head of the clause to which it belongs:

<!-- en: Those are our wishes, but I have no real hopes. -->
```sdparse
esos son nuestros deseos , pero esperanzas de verdad yo no tengo ningunas \n those are our wishes , but hopes of reality I not have none
nsubj(deseos, esos)
cop(deseos, son)
det(deseos, nuestros)
conj(deseos, tengo)
punct(tengo, ,-5)
cc(tengo, pero)
case(verdad, de)
nmod(esperanzas, verdad)
nsubj(tengo, yo)
advmod(tengo, no)
obj(tengo, ningunas)
dislocated(tengo, esperanzas)
nsubj(wishes, those)
cop(wishes, are)
det(wishes, our)
conj(wishes, have)
punct(have, ,-19)
cc(have, but)
case(reality, of)
nmod(hopes, reality)
nsubj(have, I)
advmod(have, not)
obj(have, none)
dislocated(have, hopes)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->

## French (`fr`)

*Shortdef: dislocated elements* · [Open original page](/languages/fr/dep/dislocated)

The `dislocated` relation is used for fronted or postposed elements that do not fulfil the usual core grammatical relations of a sentence.
Dislocated elements are attached to the same governor as the dependent that they double for.

This construction is quite frequent in spoken French.

Since 2.18, this relation is refined in the treebanks **French-GSD**, **French-ParisStories**, **French-Rhapsodie** and **French-Sequoia**, with the relations [`dislocated:subj`](https://universaldependencies.org/languages/fr/dep/dislocated-subj), [`dislocated:obj`](https://universaldependencies.org/languages/fr/dep/dislocated-obj), [`dislocated:obl`](https://universaldependencies.org/languages/fr/dep/dislocated-obl) and [`dislocated:mod`](https://universaldependencies.org/languages/fr/dep/dislocated-mod).

```sdparse
Pierre je ne l' aime pas beaucoup  \n Peter I don't like him much
dislocated(aime, Pierre)
obj(aime, l')
```

```sdparse
lui il avait passé les quatres nuits ou trois nuits à ramper dans les décombres \n He had spent the four nights or three nights crawling in the rubble
dislocated(passé, lui)
nsubj(passé, il)
```

```sdparse
c' est déjà arrivé ça \n  it's already happened
dislocated(arrivé, ça)
nsubj(arrivé, c')
```

```sdparse
ces rails du tram eh ben je vais les longer \n these tram rails well I'm gonna walk along them
dislocated(longer, rails)
obj(longer, les)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->

## Italian (`it`)

*Shortdef: dislocated elements* · [Open original page](/languages/it/dep/dislocated)

The <code>dislocated</code> relation is used for fronted or postposed elements that do not fulfill the usual core grammatical relations of a sentence. 
In Italian we use this relation in cases of clitic doubling, by considering the clitic pronoun as the core argument of the predicate and the lexical element (be it fronted or postposed)
as the dislocated item of the same predicate.

```sdparse
Wojtyla non l' avevo mai sentito parlare così . 
obj(sentito, l')
dislocated(sentito, Wojtyla)
```
```sdparse
l' occasione propizia glie l' ha offerta Alija Izetbegovic
det(occasione, l'-1)
obj(offerta, l'-5)
dislocated(offerta, occasione)
nsubj(offerta, Alija)
```
```sdparse
li abbiamo cacciati già i fascisti
obj(cacciati, li)
dislocated(cacciati, fascisti)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:43 CET -->

## Portuguese (`pt`)

*Shortdef: dislocated elements* · [Open original page](/languages/pt/dep/dislocated)

The `dislocated` relation is used for fronted or postposed elements
that do not fulfill the usual core grammatical relations of a
sentence. These elements often appear to be in the periphery of the sentence, and may be separated off with a comma intonation.

It is used for fronted elements that introduce the topic of a sentence. The dislocated element attaches to the head of the clause to which it belongs:


```sdparse
Quantos artistas , quer estrangeiros quer nacionais , a festa de toiros tem motivado.
dislocated(motivado, artistas)
```

However, it would not be used for a topic-marked noun that is also the subject of the sentence; this would be an [`nsubj`](https://universaldependencies.org/languages/pt/dep/nsubj).

It is also used for postposed elements. The dislocated elements attach to the same governor as the dependent that they double for. Right dislocated elements are frequent in spoken languages.

```sdparse
O fado , esse , ficou aquém.
dislocated(ficou, esse)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:43 CET -->

## Old French (`fro`)

*Shortdef: dislocated elements* · [Open original page](/languages/fro/dep/dislocated)

The `dislocated` relation is used for fronted or postposed elements. 
The dislocated elements are attached to the same governor as the dependent that they double for. 

```conllu
**visual-style 7 2 dislocated	color:blue**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	Li	_	DET	DETdef	_	2	det	_	_
2	quens	_	NOUN	NOMcom	_	7	dislocated	_	_
3	Rollant	_	PROPN	NOMpro	_	2	flat	_	_
4	il	_	PRON	PROper	_	7	nsubj	_	_
5	est	_	VERB	VERcjg	_	7	cop	_	_
6	mult	_	ADV	ADVgen	_	7	advmod	_	_
7	irascut	_	VERB	VERppe	_	0	root	_	_

```

```conllu
**visual-style 4 6 dislocated	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Ceste	_	DET	DETdem	_	2	det	_	_
2	parole	_	NOUN	NOMcom	_	4	obj	_	_
3	ot	_	VERB	VERcjg	_	4	aux	_	_
4	escoutee	_	VERB	VERppe	_	0	root	_	_
5	Li	_	DET	DETdef	_	6	det	_	_
6	seneschax	_	NOUN	NOMcom	_	4	dislocated	_	_
7	il	_	PRON	PROper	_	4	nsubj	_	_
8	et	_	CCONJ	CONcoo	_	10	cc	_	_
9	ses	_	DET	DETpos	_	10	det	_	_
10	frere	_	NOUN	NOMcom	_	7	conj	_	_

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->
