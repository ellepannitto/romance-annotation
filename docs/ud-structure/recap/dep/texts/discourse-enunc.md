<!-- Editable language-specific texts for `dep/discourse:enunc` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Occitan (`oc`)

*Shortdef: enunciative particle* · [Open original page](/languages/oc/dep/discourse-enunc)

The Gascon varieties of Occitan has enunciative particles, which signal the modality of the sentence or clause. They are obligatory (although they can be elided in some phonetic contexts), they have a fixed position in the clause (before the main predicate, but after the subject if the subject is realized), and they can only be separated from the predicate by clitics. 

Most frequent ones include: 

- *que* (declarative, assertive)
- *ja* (declarative, assertive, underlines the certainty)
- *e* (interrogative)
- *be* (exclamative)

`discourse:enunc` is used to attach these particles to the predicate of the clause they belong to.



```conllu
**visual-style 7 6 discourse:enunc	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**

1	Un	_	DET	_	_	2	det	_	a
2	gojat	_	NOUN	_	_	7	nsubj	_	young-man
3	gran	_	ADJ	_	_	2	amod	_	tall
4	e	_	CCONJ	_	_	5	cc	_	and
5	espatlut	_	ADJ	_	_	3	conj	_	broad-shouldered
6	qu'	_	PART	_	_	7	discourse:enunc	_	PART
7	entrè	_	VERB	_	_	0	root	_	entered
8	.	_	PUNCT	_	_	7	punct	_	Gloss=.


1	A	_	_	_	_	0	_	_	_
2	tall	_	_	_	_	0	_	_	_
3	and	_	_	_	_	0	_	_	_
4	broad-shouldered	_	_	_	_	0	_	_	_
5	young	_	_	_	_	0	_	_	_
6	man	_	_	_	_	0	_	_	_
7	entered	_	_	_	_	0	_	_	_
8	.	_	_	_	_	0	_	_	_

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->

## Old Occitan (`pro`)

*Shortdef: enunciative particle* · [Open original page](/languages/pro/dep/discourse-enunc)

Gascon varieties of Modern Occitan have enunciative particles which signal the modality of the sentence or clause. They are obligatory (although they can be elided in some phonetic contexts), they have a fixed position in the clause (before the main predicate, but after the subject if the subject is realized), and they can only be separated from the predicate by clitics. 
Most frequent ones include: 

- *que* (declarative, assertive)
- *ja* (declarative, assertive, underlines the certainty)
- *e* (interrogative)
- *be* (exclamative)

In Old Gascon, we see the emergence of the declarative particle *que*.
In the Old Gascon corpus **UD_Old_Occitan-CorAG** `discourse:enunc` is used to attach these particles to the predicate of the clause they belong to.

Some examples from **UD_Occitan-CorAG**:

```sdparse
e-l judgament que deu ester feit e complid ses tot tens ades \n and the judgment has to be made and completed without delay then
discourse:enunc(deu, que)
```

```sdparse
E que-ls dam per for que totz ans se cabien judges em-Banheres\n And we give them as a law that every year judges should change in Banières
discourse:enunc(dam, que)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->
