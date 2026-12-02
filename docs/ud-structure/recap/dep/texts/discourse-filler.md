<!-- Editable language-specific texts for `dep/discourse:filler` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: filler sound in spoken data* · [Open original page](/languages/es/dep/discourse-filler)

The `discourse:filler` subtype of the [`discourse`](https://universaldependencies.org/u/dep/discourse.html) relation is used in spoken data for sounds
that have no syntactic or semantic function (they correspond to a pause rather than a real word).
The filler is attached to the head of the phrase in which it occurs.

```sdparse
Yo le suelo decir a mi hermano : Joe , cuidao , eh . \n I him use-to say to my brother : Joe , careful , eh .
discourse:filler(cuidao, eh-13)
```



<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->

## French (`fr`)

*Shortdef: filler sound in spoken data* · [Open original page](/languages/fr/dep/discourse-filler)

The `discourse:filler` subtype of the [`discourse`](https://universaldependencies.org/languages/fr/dep/discourse) relation is used in spoken data for speaker sounds acting as filled pauses to prolong planning time (they correspond to a pause rather than a real word).

```sdparse
alors, euh, c'est pas compliqué . \n then, um, it's not complicated 
discourse:filler(alors,euh)
```

```sdparse
je vais traverser, euh, le boulevard Gambetta . \n I'm going to cross, um, Gambetta Boulevard
discourse:filler(traverser,euh)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->

## Italian (`it`)

*Shortdef: filler* · [Open original page](/languages/it/dep/discourse-filler)

The specialization is used in KIParla, a corpus of spoken Italian, for fillers: filled pauses (*eh*, *ehm*) and function words (typically *e*) that fill a pause while the speaker plans the continuation and do not contribute to the syntax of the clause. The filler is attached to the word it precedes.

It differs from [`discourse`](https://universaldependencies.org/languages/it/dep/discourse), which covers discourse particles and markers with a pragmatic function (*allora*, *appunto*, *diciamo*), and from [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), which marks material that is repaired.

```conllu
**text = eh sì**
1	eh	eh	INTJ	_	_	2	discourse:filler	_	_
2	sì	sì	ADV	_	_	0	root	_	_
```

```conllu
**text = e no questo è suo**
1	e	e	CCONJ	_	_	2	discourse:filler	_	_
2	no	no	ADV	_	_	0	root	_	_
3	questo	questo	PRON	_	_	5	nsubj	_	_
4	è	essere	AUX	_	_	5	cop	_	_
5	suo	suo	DET	_	_	2	conj	_	_
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->
