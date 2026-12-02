<!-- Editable language-specific texts for `dep/parataxis:parenth` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: parataxis parenthesical* · [Open original page](/languages/fr/dep/parataxis-parenth)

Only in **UD_French-Spoken**, the `parataxis:parenth` relation is used for parenthetical clauses.
They could constitute autonomous sentences but they are inserted within another illocutary unit.

```sdparse
Les enfants ont le droit d'avoir du temps libre ( voir ci-dessous ) \n Children have a right to free time ( see below )
parataxis:parenth(ont, voir)
```

```sdparse
alors que heinze c'est quand même assez extraordinaire hein c'est le patron de la défense \n wheras Heinze it's quite extraordinary he's the boss of defense
parataxis:parenth(patron, extraordinaire)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:11 CET -->

## Italian (`it`)

*Shortdef: parenthetical* · [Open original page](/languages/it/dep/parataxis-parenth)

The specialization is used in KIParla, a corpus of spoken Italian, for parenthetical clauses inserted inside another clause, which comment on or qualify it and after which the main clause continues. The parenthetical is attached to the head of the clause it interrupts. It differs from [parataxis:insert](parataxis-insert), which is used for an inserted reporting clause (*dicono*, *sai*), and from [parataxis:restart](parataxis-restart), where the speaker abandons the main construction.

```conllu
**text = il colloquio consiste così come descritto sul programma nella analisi**
1	il	il	DET	_	_	2	det	_	_
2	colloquio	colloquio	NOUN	_	_	3	nsubj	_	_
3	consiste	consistere	VERB	_	_	0	root	_	_
4	così	così	ADV	_	_	6	advmod	_	_
5	come	come	SCONJ	_	_	6	mark	_	_
6	descritto	descrivere	VERB	_	_	3	parataxis:parenth	_	_
7-8	sul	_	_	_	_	_	_	_	_
7	su	su	ADP	_	_	9	case	_	_
8	il	il	DET	_	_	9	det	_	_
9	programma	programma	NOUN	_	_	6	obl	_	_
10-11	nella	_	_	_	_	_	_	_	_
10	in	in	ADP	_	_	12	case	_	_
11	la	il	DET	_	_	12	det	_	_
12	analisi	analisi	NOUN	_	_	3	obl	_	_
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:11 CET -->
