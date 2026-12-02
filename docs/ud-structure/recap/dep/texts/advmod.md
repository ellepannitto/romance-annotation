<!-- Editable language-specific texts for `dep/advmod` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: adverbial modifier* · [Open original page](/languages/es/dep/advmod)

An adverbial modifier of a word is a (non-clausal) adverb or adverbial phrase (ADVP) that serves to modify the meaning of the word.

```sdparse
Pedro habla demasiado rápido . \n Pedro speaks too fast .
advmod(habla, rápido)
advmod(rápido, demasiado)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:15 CET -->

## French (`fr`)

*Shortdef: adverbial modifier* · [Open original page](/languages/fr/dep/advmod)

An adverbial modifier of a word is a (non-clausal) adverb or adverbial phrase that serves to modify the meaning of the word.

```sdparse
Ca devrait être fortement souligné \n It should be strongly emphasised
advmod(souligné, fortement)
```

```sdparse
moins souvent \n less often
advmod(souvent, moins)
```

```sdparse
le jour le plus long \n the longest day
advmod(long, plus)
```

**UD_French-Spoken** uses the `advmod` relation, here are a few examples:

```sdparse
je connaissais très bien Marc Allégret \n I knew Marc Allégret very well
advmod(connaissais, bien)
advmod(bien, très)
```

```sdparse
c'est vraiment très agréable \n it's really very pleasant
advmod(agréable, très)
advmod(agréable, vraiment)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:15 CET -->

## Italian (`it`)

*Shortdef: adverbial modifier* · [Open original page](/languages/it/dep/advmod)

An adverbial modifier of a word is a (non-clausal) adverb or adverbial phrase that serves to modify the meaning of the word. In Italian adverbial modifiers cover all adverbs functioning as modifiers as well as pronominal adverbs.

<code>advmod</code> is used in the following cases:

* adverbial modifiers involving different types of parts of speech

```sdparse
Si abbatte/VERB indistintamente su uomini e donne
advmod(abbatte, indistintamente)
```
```sdparse
Poco/ADV dopo/ADV li fucilarono/VERB .
advmod(dopo, Poco)
advmod(fucilarono, dopo)
```
```sdparse
una strada abbastanza/ADV frequentata/ADJ 
advmod(frequentata, abbastanza)
```
```sdparse
cinque anni/NOUN fa/ADV
advmod(anni, fa)
```

* pronominal adverbs modifying verbs

```sdparse
di questi problemi se ne occupano/verb i preti
advmod(occupano, ne)
```

* non-prepositional multiword expressions (like *pian piano*, *vale a dire*, *d'ora in avanti*, *oltre che*).  

```sdparse
ogni fatto costituisce di/ADP per/ADP sé/PRON inadempimento .
advmod(costituisce, di)
fixed(di, per)
fixed(di, sé)
```
```sdparse
meno/ADV che/SCONJ meno/ADV quella di essere a conoscenza dei segreti 
advmod(quella, meno-1)
fixed(meno-1, che)
fixed(meno-1, meno-3)
```
```sdparse
vale/VERB a/ADP dire/VERB il cuore della Finanziaria
advmod(cuore, vale)
fixed(vale, a)
fixed(vale, dire)
```

**NB** For prepositional multiword expressions the correct relations are [`case`](https://universaldependencies.org/languages/it/dep/case) or [`mark`](https://universaldependencies.org/languages/it/dep/mark).

Adverbials realized by noun phrases or adpositional phrases are instead covered by the relation [`obl`](https://universaldependencies.org/languages/it/dep/obl):

```sdparse
oggi la canto qui da voi
advmod(canto, oggi)
advmod(canto, qui)
obl(canto, voi)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:15 CET -->

## Portuguese (`pt`)

*Shortdef: adverbial modifier* · [Open original page](/languages/pt/dep/advmod)

An adverbial modifier of a word is a (non-clausal) [adverb](u-pos/ADV)
or adverbial phrase that serves to modify the meaning of the word.

Note that in some grammatical traditions, the term _adverbial
modifier_ covers constituents that function like adverbs regardless
whether they are realized by adverbs, adpositional phrases, or nouns
in particular morphological [cases](u-feat/Case).  We differentiate
adverbials realized as adverbs _(advmod)_ and adverbials realized by
noun phrases or adpositional phrases ([`nmod`](https://universaldependencies.org/languages/pt/dep/nmod)).

```sdparse
Seca afeta pouco a produção de grãos.
advmod(afeta, pouco)
```

```sdparse
O fã daquela época vai ser fã sempre.
advmod(fã, sempre)
```

```sdparse
Talvez isto seja muito barulho por nada.
advmod(barulho, talvez)
```

Note that in the last example, the relation hold between the adverb
("talvez") and the head of the main clause ("barulho", since it is a
copular clause).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:15 CET -->

## Romanian (`ro`)

*Shortdef: adverbial modifier* · [Open original page](/languages/ro/dep/advmod)

An adverbial modifier of a word is an adverb or adverbial phrase that serves to modify the meaning of the word.

```sdparse
Merg la munte mâine . \n Go-I at mountain tomorrow . (I am going into the mountains tomorrow.)
advmod(Merg, mâine)
```

```sdparse
Cititul noaptea nu este sănătos . \n Reading night not is healthy . (It is not healthy to read at night.)
advmod(Cititul, noaptea)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:15 CET -->

## Old French (`fro`)

*Shortdef: adverbial modifier* · [Open original page](/languages/fro/dep/advmod)

An adverbial modifier (`advmod`) of a word is a (non-clausal) adverb or adverbial phrase that serves to modify a predicate or a modifier word.

```conllu
**visual-style 3 1 advmod	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
1	Puis	_	ADV	ADVgen	_	3	advmod	_	_
2	se	_	PRON	PROper	_	3	expl	_	_
3	remaint	_	VERB	VERcjg	_	0	root	_	_

```

This relation is used for adverbs of negation too.

```conllu
**visual-style 6 3 advmod	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
1	Car	_	CCONJ	CONcoo	_	6	cc:nc	_	_
2	amors	_	NOUN	NOMcom	_	6	nsubj	_	_
3	ne	_	ADV	ADVneg	_	6	advmod	_	_
4	se	_	PRON	PROper	_	6	Rfc	_	_
5	puet	_	VERB	VERcjg	_	6	aux	_	_
6	celer	_	VERB	VERinf	_	0	root	_	_

```

`advmod` relations are modifiers of predicates and modifiers of other modifier words like adjectives or adverbs too.

```conllu
**visual-style 7 6 advmod	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 6 5 advmod	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
1	Et	_	CCONJ	CONcoo	_	7	cc:nc	_	_
2	il	_	PRON	PROper	_	7	nsubj	_	_
3	i	_	PRON	PROadv	_	7	obl	_	_
4	est	_	VERB	VERcjg	_	7	aux	_	_
5	mot	_	ADV	ADVgen	_	6	advmod	_	_
6	tost	_	ADV	ADVgen	_	7	advmod	_	_
7	venuz	_	VERB	VERppe	_	0	root	_	_

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:15 CET -->
