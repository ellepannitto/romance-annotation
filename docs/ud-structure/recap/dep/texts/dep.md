<!-- Editable language-specific texts for `dep/dep` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: unspecified dependency* · [Open original page](/languages/fr/dep/dep)

A dependency is labeled as `dep` when a more precise dependency relation between two words cannot be determined.
This may be because of a weird grammatical construction, a limitation in software, a parser error, or because of an unresolved long distance dependency.

In French corpora, it is used for instance for euphonic element like *t* in:

```sdparse
Que se passe -t -il ? \n What happens?
dep(-il,-t)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->

## Italian (`it`)

*Shortdef: unspecified dependency* · [Open original page](/languages/it/dep/dep)

A dependency is labeled as <code>dep</code> when a system is unable to determine a more precise dependency relation between two words. This may be because of a weird grammatical construction, a limitation in software, a parser error, or because of an unresolved long distance dependency. This is also the case of "broken" sentences like the one below.

```sdparse
è opportuno estendere tale programma vista la necessità di :
dep(necessità, di)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->

## Portuguese (`pt`)

*Shortdef: unspecified dependency* · [Open original page](/languages/pt/dep/dep)

A dependency is labeled as `dep` when a system is unable to
determine a more precise dependency relation between two words.  This
may be because of a weird grammatical construction, a limitation in
software (e.g. the Stanford Dependency conversion), a parser error, or
because of an unresolved long distance dependency.

```sdparse
Fica assim totalmente sinalizado o percurso
dep(Fica, sinalizado)
```

In this example `dep` is used due the ambiguity of _sinalizado_  between adjective and verb participle.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->

## Ligurian (`lij`)

*Shortdef: unspecified dependency* · [Open original page](/languages/lij/dep/dep)

Euphonic _l’_ is a separate [`PART`](https://universaldependencies.org/languages/lij/pos/PART) token attached to the head of its clause with `dep`. It occurs before vowel-initial finite verb forms.

```conllu
1	a	o	DET	_	_	2	det	_	Gloss=the
2	figgiña	figgiña	NOUN	_	_	5	nsubj	_	Gloss=little-girl
3	a	o	PRON	_	_	5	expl	_	Gloss=she
4	l’	l'	PART	_	_	5	dep	_	SpaceAfter=No
5	arriva	arrivâ	VERB	_	_	0	root	_	Gloss=arrives

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:37 CET -->
