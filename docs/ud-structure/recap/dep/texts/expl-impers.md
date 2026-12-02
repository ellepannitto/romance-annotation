<!-- Editable language-specific texts for `dep/expl:impers` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Italian (`it`)

*Shortdef: impersonal expletive* · [Open original page](/languages/it/dep/expl-impers)

The relation <code>expl:impers</code> is a sub-class of <code>expl</code>, specific for the impersonal use of the clitic pronoun *si*. We can have an impersonal construction for every verb (transitive or intransitive) when the role of subject is played by the clitic itself, as an undefined subject.

```sdparse
Si prevede che viaggerà .
expl:impers(prevede, Si)
```

If there's a clitic in a construction with a modal or an auxiliary verb, then generally it is an impersonal construction. 

```sdparse
Si può procedere a sequestro .
expl:impers(procedere, Si)
```

In the construction with both *ci* and *si* (construction of the impersonal *ci*), the first clitic is marked as <code>expl</code>, while *si* as <code>expl:impers</code>, as follows.  

```sdparse
E' stata quello che ci si attendeva .
expl:impers(attendeva, si)
expl(attendeva, ci)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:45 CET -->

## Ligurian (`lij`)

*Shortdef: impersonal expletive* · [Open original page](/languages/lij/dep/expl-impers)

The `expl:impers` relation is used for impersonal _se_ in clauses with no syntactic subject. The verb shows default third-person singular agreement. In _se perde conoscensa_ “one loses consciousness”, _conoscensa_ remains [`obj`](https://universaldependencies.org/u/dep/obj.html).

```conllu
1	se	se	PRON	_	_	2	expl:impers	_	Gloss=one
2	perde	perde	VERB	_	Number=Sing|Person=3	0	root	_	Gloss=loses
3	conoscensa	conoscensa	NOUN	_	_	2	obj	_	Gloss=consciousness

```

In reflexive passives with a syntactic subject, the clitic takes [`expl:pass`](https://universaldependencies.org/languages/lij/dep/expl-pass) instead.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:45 CET -->
