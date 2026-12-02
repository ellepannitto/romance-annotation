<!-- Editable language-specific texts for `dep/csubj:pass` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: clausal passive subject* · [Open original page](/languages/es/dep/csubj-pass)

The relation `csubj:pass` is a subtype of [`csubj`](https://universaldependencies.org/languages/es/dep/csubj) and it is used for a clause that functions
as the subject of another, passive clause.


```sdparse
Es sabido que Maria llega siempre tarde . \n It is known that Maria arrives always late .
csubj:pass(sabido, llega)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->

## French (`fr`)

*Shortdef: clausal passive subject* · [Open original page](/languages/fr/dep/csubj-pass)

A clausal passive subject is a clausal syntactic subject of a passive clause.
It is not a very common construction in French (5 occurrences in the 7 corpora).
In the example below, _qu'il avait triché_ is the clausal subject.

```sdparse
Qu'il avait triché était cru par tout le monde \n That he cheated was believed by everyone
csubj:pass(cru, triché)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->

## Italian (`it`)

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
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->

## Portuguese (`pt`)

*Shortdef: clausal passive subject* · [Open original page](/languages/pt/dep/csubj-pass)

A clausal passive subject is a clausal syntactic subject of a passive
clause (or more generally, any voice where the proto-agent argument does not become the subject
of the clause). In the example below, *que ele mentiu* is the subject.

```sdparse
Que ela mentiu foi suspeito por todos.
csubj:pass(suspeito, mentiu)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->

## Romanian (`ro`)

*Shortdef: clausal passive subject* · [Open original page](/languages/ro/dep/csubj-pass)

A clausal passive subject is a clausal syntactic subject of a passive clause:

```sdparse
Cine a încălcat legea a fost pedepsit de instanță . \n Who has broken law-the has been punished by court .
csubj:pass(pedepsit, încălcat)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->

## Ligurian (`lij`)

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
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->
