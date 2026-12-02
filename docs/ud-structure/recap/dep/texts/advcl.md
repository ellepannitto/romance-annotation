<!-- Editable language-specific texts for `dep/advcl` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: adverbial clause modifier* · [Open original page](/languages/es/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc. The dependent must be clausal (or else it is an advmod) and the dependent is the main predicate of the clause.

```sdparse
Me vió mientras lavaba los platos.
advcl(vió, lavaba)
```
```sdparse
Le habló para crear una cuenta
advcl(habló, crear)
```
```sdparse
Estaba cansado cuando lo vi
advcl(cansado, vi)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## French (`fr`)

*Shortdef: adverbial clause modifier* · [Open original page](/languages/fr/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier not as a core complement.
This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc.
The dependent must be clausal (or else it is an [`advmod`](https://universaldependencies.org/languages/fr/dep/advmod)) and the dependent is the main predicate of the clause.

```sdparse
L'accident s'est produit quand il faisait noir \n The accident happened when it was dark
advcl(produit, faisait)
```

```sdparse
Il faut venir tôt pour avoir de la place \n One needs to get there early to have a seat
advcl(venir, avoir)
```

Here are some examples from **UD_French-Spoken**:

```sdparse
ils ont fait médecine parce que euh ça va être un métier stable \n they studied medecine because uh it's gonna be a steady job
advcl(fait, va)
```

```sdparse
ça donne un aspect plus moderne quand même si tu mets le tissu tout autour \n it gives a more modern look if you put the fabric all around
advcl(donne, mets)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## Italian (`it`)

*Shortdef: adverbial clause modifier* · [Open original page](/languages/it/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier, not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc. The dependent must be clausal (otherwise it is an <code>advmod</code>) and the dependent is the main predicate of the clause (a verbal predicate or a noun if the verb is omitted).

`advcl` covers the following typology of cases:

* participial modifiers

```sdparse
Muore folgorata/VERB[VerbForm=Part] sotto la doccia
advcl(Muore, folgorata)
```

* finite clausal modifiers

```sdparse
Quando lui muore/VERB[VerbForm=Fin] l' azienda sbanda paurosamente
advcl(sbanda, muore)
```

* infinitival modifiers

```sdparse
Mi fecero pagare gli hezbollah per liberare/VERB[VerbForm=Inf] due ostaggi
advcl(pagare, liberare)
```

* gerundival modifiers

```sdparse
risolvere i problemi di approvvigionamento alimentare acquistando/VERB[VerbForm=Ger] una fazenda
advcl(risolvere, acquistando)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## Portuguese (`pt`)

*Shortdef: adverbial clause modifier* · [Open original page](/languages/pt/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or
other predicate (adjective, etc.), as a modifier not as a core
complement. This includes things such as a temporal clause,
consequence, conditional clause, purpose clause, etc. The dependent
must be clausal (or else it is an [`advmod`](https://universaldependencies.org/languages/pt/dep/advmod)) and the dependent is the
main predicate of the clause.

```sdparse
Na Vila, quando recebo a bola, tenho que ficar olhando sua trajetória, para não ser surpreendido.

advcl(recebo, olhando)  (temporal clause)
advcl(surpreendido, olhando)  (purpose clause)
```

```sdparse
Eles tiveram que fazer isso se os escravos fossem superiores em qualidades que os próprios brancos valorizavam, onde estaria a justificativa moral para mantê-los escravizados?

advcl(superiores, tiveram) (conditional clause)
```

Note in the example above, that the `advcl` relation holds between an
`ADJ` and a `VERB`, since the head of the adverbial clause ("se os
escravos fossem superiores em qualidades que os próprios brancos
valoriavam") is "superiores", as the verb to be ("fossem") holds a
`cop` relation and therefore it is not the head (the main predicate)
of the clause.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## Romanian (`ro`)

*Shortdef: adverbial clause modifier* · [Open original page](/languages/ro/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc. The dependent must be clausal (or else it is an advmod) and the dependent is the main predicate of the clause.

```sdparse
Sunt bucuros pentru că am luat examenul . \n Am glad because have-I passed exam-the. (I am glad because I passed the exam.)
advcl(bucuros, luat)
```

```sdparse
Ajungând la birou, a observat că îi lipsește cheia . \n Arriving at office, has noticed that to-him lacks key-the . (When arriving at the office, he noticed that didn't have the key.)
advcl(observat, Ajungând)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## Old French (`fro`)

*Shortdef: adverbial clause modifier* · [Open original page](/languages/fro/dep/advcl)

An adverbial clause modifier (`advcl`) is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc. The dependent must be clausal and the dependent is the main predicate of the clause.

```conllu
**visual-style 7 5 advcl	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	se	_	SCONJ	CONsub	_	5	mark	_	_
2	j'	_	PRON	PROper	_	5	nsubj	_	_
3	ai	_	VERB	VERcjg	_	5	aux	_	_
4	or	_	ADV	ADVgen	_	5	advmod	_	_
5	perdu	_	VERB	VERppe	_	7	advcl	_	_
6	je	_	PRON	PROper	_	7	nsubj	_	_
7	gaaignerai	_	VERB	VERcjg	_	0	root	_	_
8	une	_	DET	DETndf	_	10	det	_	_
9	autre	_	ADJ	ADJind	_	10	amod	_	_
10	fois	_	NOUN	NOMcom	_	7	obl	_	_

```

```conllu
**visual-style 5 6 advcl	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
1	car	_	CCONJ	CONcoo	_	5	cc:nc	_	_
2	ja	_	ADV	ADVgen	_	5	advmod	_	_
3	s'	_	PRON	PROper	_	5	expl	_	_
4	en	_	ADV	PROadv	_	5	obl	_	_
5	fuient	_	VERB	VERcjg	_	0	root	_	_
6	ferant	_	VERB	VERppa	_	5	advcl	_	_

```

Typical structure in Old French :

```conllu
**visual-style 1 4 advcl	color:blue**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Fait	_	VERB	VERcjg	_	0	root	_	_
2	sun	_	DET	DETpos	_	3	det	_	_
3	eslais	_	NOUN	NOMcom	_	1	obj	_	_
4	veant	_	VERB	VERppa	_	1	advcl	_	_
5	cent	_	DET	DETcar	_	6	nummod	_	_
6	mil	_	DET	DETcar	_	7	nummod	_	_
7	humes	_	NOUN	NOMcom	_	4	nsubj	_	_

```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->
