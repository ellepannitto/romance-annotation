<!-- Editable language-specific texts for `dep/nsubj:outer` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Italian (`it`)

*Shortdef: outer clause nominal subject* · [Open original page](/languages/it/dep/nsubj-outer)

As of version 2.10, this relation specifies a nominal subject of a copular clause whose predicate is itself a clause, 
to signal that it is not the subject of the nested clause. Its clausal counterpart is [`csubj:outer`](https://universaldependencies.org/languages/it/dep/csubj).
See discussion of [Predicate Clauses](https://universaldependencies.org/it/overview/complex-syntax.html#predicate-clauses).

```sdparse
-ROOT- L' obiettivo è che quel bambino torni a casa .
nsubj:outer(torni, obiettivo)
cop(torni, è)
mark(torni, che)
nsubj(torni, bambino)
root(-ROOT-, torni)
```

The `:outer` subtype is *not* intended for most nominal subjects of copular clauses—only those where the predicate is itself a clause. 
Plain [`nsubj`](https://universaldependencies.org/languages/it/dep/nsubj) (or another subtype) will be appropriate if the copular clause predicate is a nominal, adjective, etc.:

```sdparse
Le chiavi dei suoi film sono fin troppo leggibili .
nsubj(leggibili, chiavi)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:59 CET -->

## Ligurian (`lij`)

*Shortdef: outer nominal subject* · [Open original page](/languages/lij/dep/nsubj-outer)

The `nsubj:outer` relation is used for the nominal subject of a copular clause whose predicate is itself a clause, distinguishing it from any subject internal to the predicate clause.

```conllu
1	l’	o	DET	_	_	2	det	_	Gloss=the|SpaceAfter=No
2	obiettivo	obiettivo	NOUN	_	_	7	nsubj:outer	_	Gloss=goal
3	o	o	PRON	_	_	7	expl	_	Gloss=it
4	l’	l'	PART	_	_	7	dep	_	SpaceAfter=No
5	é	ëse	AUX	_	_	7	cop	_	Gloss=is
6	de	de	ADP	_	_	7	mark	_	Gloss=to
7	passâ	passâ	VERB	_	_	0	root	_	Gloss=exceed
8	i	o	DET	_	_	10	det	_	Gloss=the
9	120mia	120mia	NUM	_	_	10	nummod	_	Gloss=120,000
10	vixitatoî	vixitatô	NOUN	_	_	7	obj	_	Gloss=visitors

```

When an infinitival clause instead functions as the subject of a nominal copular predicate, the nominal predicate is the head and the infinitival clause takes plain [`csubj`](https://universaldependencies.org/u/dep/csubj.html).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:59 CET -->
