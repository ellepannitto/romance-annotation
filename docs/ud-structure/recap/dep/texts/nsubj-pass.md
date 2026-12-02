<!-- Editable language-specific texts for `dep/nsubj:pass` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: passive nominal subject* · [Open original page](/languages/es/dep/nsubj-pass)

The relation `nsubj:pass` is a subtype of [`nsubj`](https://universaldependencies.org/languages/es/dep/nsubj) and it is used for nominals that function
as subjects in a passive clause.


```sdparse
Pedro ha sido invitado por Juan . \n Pedro has been invited by Juan .
nsubj:pass(invitado, Pedro)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:59 CET -->

## French (`fr`)

*Shortdef: passive nominal subject* · [Open original page](/languages/fr/dep/nsubj-pass)

A passive nominal subject is a noun phrase which is the syntactic subject of a passive clause.

```sdparse
La course a été gagnée par le plus jeune participant . \n The race got won by the youngest participant .
nsubj:pass(gagnée, course)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:59 CET -->

## Italian (`it`)

*Shortdef: passive nominal subject* · [Open original page](/languages/it/dep/nsubj-pass)

A passive nominal subject is a noun phrase which is the syntactic subject of a passive clause (or more generally, any voice where the proto-agent argument does not become the subject of the clause).

```sdparse
Orejuela è stato trasferito a Bogotà.
nsubj:pass(trasferito, Orejuela)
```
```sdparse
Vengono applicate placche .
nsubj:pass(applicate, placche)
```
```sdparse
Tutte le persone sono state poi trasportate a Brindisi.
nsubj:pass(trasportate, persone)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:59 CET -->

## Portuguese (`pt`)

*Shortdef: passive nominal subject* · [Open original page](/languages/pt/dep/nsubj-pass)

A passive nominal subject is a noun phrase which is the syntactic
subject of a passive clause (or more generally, any voice where the proto-agent argument does not become the subject of the clause).

```sdparse
Peças podem ser encontradas em leilão
nsubj:pass(encontradas, Peças)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:59 CET -->

## Romanian (`ro`)

*Shortdef: passive nominal subject* · [Open original page](/languages/ro/dep/nsubj-pass)

A passive nominal subject is a noun phrase which is the syntactic subject of a passive clause.

```sdparse
Cântecul a fost compus de interpret . \n Song-the has been composed by singer .
nsubj:pass(compus, Cântecul)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:59 CET -->

## Ligurian (`lij`)

*Shortdef: nominal passive subject* · [Open original page](/languages/lij/dep/nsubj-pass)

The `nsubj:pass` relation is used for the nominal subject of a passive predicate.

```conllu
1	a	o	DET	_	_	2	det	_	Gloss=the
2	deçixon	deçixon	NOUN	_	_	7	nsubj:pass	_	Gloss=decision
3	a	o	PRON	_	_	7	expl	_	Gloss=it
4	l’	l'	PART	_	_	7	dep	_	SpaceAfter=No
5	é	ëse	AUX	_	_	7	aux	_	Gloss=has
6	stæta	ëse	AUX	_	_	7	aux:pass	_	Gloss=been
7	piggiâ	piggiâ	VERB	_	_	0	root	_	Gloss=taken

```

The same relation is used for the nominal subject of reflexive passive and mediopassive constructions whose clitic takes [`expl:pass`](https://universaldependencies.org/languages/lij/dep/expl-pass). A clausal passive subject takes [`csubj:pass`](https://universaldependencies.org/languages/lij/dep/csubj-pass).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:59 CET -->
