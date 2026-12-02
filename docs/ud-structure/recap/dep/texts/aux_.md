<!-- Editable language-specific texts for `dep/aux` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: auxiliary* · [Open original page](/languages/es/dep/aux_)

An auxiliary of a clause is a non-main verb of the clause, e.g., a modal auxiliary, or a form of "estar", "ser" or "haber" in a periphrastic tense.

Spanish modal auxiliaries include (Butt and Benjamin, 2013):

- poder
- saber
- querer
- soler
- deber
- haber (que, de)


```sdparse
Regan ha muerto . \n Regan has died .
aux(muerto, ha)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:23 CET -->

## French (`fr`)

*Shortdef: auxiliary* · [Open original page](/languages/fr/dep/aux_)

An auxiliary of a clause is a [non-main verb](u-pos/AUX) of the clause.

All French corpora uses 3 auxiliaries: _être_, _avoir_ and _faire_.
Only **UD_French-ParTUT** uses a few other modal verbs as auxiliaries: _pouvoir_, _vouloir_, _aller_.

The dependency `aux` is used in **UD_French-Spoken** and in **UD_French-FTB** for tense auxiliaries only.
**UD_French-ParTUT** uses the dependency `aux` for tense and for modal verbs.
Tense auxiliaries are annotated with the [`aux:tense`](https://universaldependencies.org/languages/fr/dep/aux-tense) relations in the four other French treebanks.

For the passive [voice](u-feat/Voice), the relation is not labeled `aux` but [`aux:pass`](https://universaldependencies.org/languages/fr/dep/aux-pass).
For the causative auxiliary _faire_, the relation is [`aux:caus`](https://universaldependencies.org/languages/fr/dep/aux-caus).

In French, both _être_ and _avoir_ can be used as tense auxiliaries.

```sdparse
Quelles conséquences cela a -t-il eu ? \n What consequences did this have ?
aux(eu, a)
```

```sdparse
c'est l'esprit qui a peut-être changé \n it's the spirit that may have changed
aux(changé,a)
```

```sdparse
je suis restée à Paris \n I stayed in Paris
aux(restée,Paris)
```

In **UD_French-ParTUT**, a few other lemma are used as auxiliaries:
```sdparse
On peut nager dans le lac \n One can swim in the lake
aux(nager, peut)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:24 CET -->

## Italian (`it`)

*Shortdef: auxiliary* · [Open original page](/languages/it/dep/aux_)

An auxiliary of a clause is a non-main verb of the clause. In Italian the two main auxiliary verbs are form of *essere* (to be), *avere* (to have); in periphrastic tenses with the progressive form is used the verb *stare* instead. Modals are also marked as auxiliary (*fare* to do, *sapere* to know, *volere* to want, *potere* to can or *dovere* must). 

* auxiliary *avere*

```sdparse
hanno sparato a sangue freddo
aux(sparato, hanno)
```

* auxiliary *essere*

```sdparse
il sequestro era avvenuto
aux(avvenuto, era)
```

* auxiliary *stare*

```sdparse
stavano realizzando un serbatoio
aux(realizzando, stavano)
```

* modal auxiliaries

```sdparse
non l' hanno potuto ascoltare
aux(ascoltare, potuto)
```
```sdparse
dovrà sparire la figura
aux(sparire, dovrà)
```

Note that the auxiliary verb used to construct the passive voice is not labeled <code>aux</code> but [`aux:pass`](https://universaldependencies.org/languages/it/dep/aux-pass).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:24 CET -->

## Portuguese (`pt`)

*Shortdef: auxiliary* · [Open original page](/languages/pt/dep/aux_)

An auxiliary of a clause is a [non-main verb](u-pos/AUX) of the
clause, e.g., a modal auxiliary, or a form of _ser, fazer_ or _ter_ in a
periphrastic tense.

Note that in Portuguese, verbs as "começar", "acabar", "terminar" are analysed as aspectualizers of the main verb (following [ROCIO, S. Começar e acabar: aspestualizadores em processo de gramaticalização](http://acervodigital.ufpr.br/bitstream/handle/1884/37207/R%20-%20T%20-%20SIRLEI%20DO%20ROCIO%20CAVALLI.pdf?sequence=3), then they should be tagged as `aux`.

Exception: Auxiliary verb used to construct the passive
[voice](u-feat/Voice) is not labeled `aux` but `auxpass`.

```sdparse
músicos talvez tenham estudado um pouco demais
aux(estudado, tenham)
```
```sdparse
O mesmo não se pode dizer
aux(dizer, pode)
```

```sdparse
Acabou assinando com o Interscope
aux(assinando, Acabou)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:24 CET -->

## Romanian (`ro`)

*Shortdef: auxiliary* · [Open original page](/languages/ro/dep/aux_)

An auxiliary of a clause is a non-main verb of the clause.

```sdparse
Aș vrea o portocală . \n Would-I want an orange .
aux(vrea, Aș)
```

Exception: The auxiliary verb used to construct the passive voice is not labeled 'aux', but 'auxpass'.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:24 CET -->

## Old French (`fro`)

*Shortdef: auxiliary* · [Open original page](/languages/fro/dep/aux_)

An `aux` (auxiliary) of a clause is a function word associated with a verbal predicate that expresses categories such as tense, mood, aspect, voice or evidentiality. 

```conllu
**visual-style 4 3 aux	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Il	_	PRON	PROper	_	4	nsubj	_	_
2	les	_	PRON	PROper	_	4	obj	_	_
3	ad	_	VERB	VERcjg	_	4	aux	_	_
4	prises	_	VERB	VERppe	_	0	root	_	_

```

Auxiliares used to construct the passive voice are also labeled aux:pass.

```conllu
**visual-style 11 4 aux:pass	color:blue**
**visual-style 9	bgColor:blue**
**visual-style 9	fgColor:white**
**visual-style 11	bgColor:blue**
**visual-style 11	fgColor:white**
1	car	_	CCONJ	CONcoo	_	4	cc:nc	_	_
2	il	_	PRON	PROimp	_	4	expl	_	_
3	n'	_	ADV	ADVneg	_	4	advmod	_	_
4	a	_	VERB	VERcjg	_	0	root	_	_
5	çaienz	_	ADV	ADVgen	_	4	advmod	_	_
6	home	_	NOUN	NOMcom	_	4	obj	_	_
7	qui	_	PRON	PROrel	_	11	nsubj	_	_
8	n'	_	ADV	ADVneg	_	11	advmod	_	_
9	ait	_	AUX	VERcjg	_	11	aux:pass	_	_
10	esté	_	VERB	VERppe	_	11	cop	_	_
11	serviz	_	VERB	VERppe	_	6	acl:relcl	_	_

```

In Old French, modal verbs are considered as semi-auxiliaries.
These semi-auxiliaries include voloir, devoir, povoir, savoir, soloir.

```conllu
**visual-style 4 3 aux	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Mais	_	CCONJ	CONcoo	_	4	cc:nc	_	_
2	je	_	PRON	PROper	_	4	nsubj	_	_
3	doi	_	VERB	VERcjg	_	4	aux	_	_
4	plorer	_	VERB	VERinf	_	0	root	_	_

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:24 CET -->
