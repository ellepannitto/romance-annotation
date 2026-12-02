<!-- Editable language-specific texts for `dep/vocative` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: vocative* · [Open original page](/languages/es/dep/vocative)

**vocative: vocative**

The *vocative* relation is used to mark dialogue participant addressed in text
(common in emails and newsgroup postings). The relation links the addressee's
name to its host sentence.

```sdparse
No me digas , hombre
vocative(digas, hombre)
```

```sdparse
Señor , podemos entender
vocative(entender, Señor)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:13 CET -->

## French (`fr`)

*Shortdef: vocative* · [Open original page](/languages/fr/dep/vocative)

The `vocative` relation is used to mark a dialogue participant addressed in text (common in conversations, emails and newsgroup postings). The relation links the addressee's name to its host sentence.

```sdparse
Les gars , faites attention ! \n Guys , be careful !
vocative(faites, gars)
```

```sdparse
David , comment ça va ? \n David, how 's it going ?
vocative(va, David)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:14 CET -->

## Italian (`it`)

*Shortdef: vocative* · [Open original page](/languages/it/dep/vocative)

The <code>vocative</code> relation is used to mark a dialogue participant addressed in a text (common in conversations, dialogue, emails, newsgroup postings, etc.). 
The relation links the addressee’s name to its host sentence.

```sdparse
Carissimi , ho ricevuto con grande piacere la vostra lettera 
vocative(ricevuto, Carissimi)
```
```sdparse
Signor presidente , onorevoli colleghi , buon anno e buon nuovo millennio .
vocative(anno, Signor)
vocative(anno, colleghi)
```

If the nominal is clearly vocative in intent, it is preferable to use the <code>vocative</code> relation.

```sdparse
Cittadini truffati da le piramidi , sostenete ci ancora e andate a protestare contro il Governo .
vocative(sostenete, Cittadini)
```

A <code>vocative</code> commonly co-occurs with a null subject.

```sdparse
" Chirac , ricorda ti Hiroshima "
vocative(ricorda, Chirac)
```

The specialization [vocative:mention](vocative-mention) is used for Twitter @-mentions.


<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:14 CET -->

## Portuguese (`pt`)

*Shortdef: vocative* · [Open original page](/languages/pt/dep/vocative)

The *vocative* relation is used to mark a dialogue participant
addressed in a text (common in conversations, dialogue, emails,
newsgroup postings, etc.).  The relation links the addressee's name to
its host sentence. A vocative commonly co-occurs with a null subject,
as in the first example below.  If the nominal is clearly vocative in
intent, the preference is to use the vocative relation.

```sdparse
Senhor , fale!
vocative(fale, Senhor)
```

```sdparse
Sr. Oliveira , o seu filme é o meu favorito .
vocative(favorito, Oliveira)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:14 CET -->

## Old French (`fro`)

*Shortdef: vocative* · [Open original page](/languages/fro/dep/vocative)

The `vocative` relation is used to mark a dialogue participant addressed.

```conllu
**visual-style 12 1 vocative	color:blue**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 12	bgColor:blue**
**visual-style 12	fgColor:white**
1	Seignurs	_	NOUN	NOMcom	_	12	vocative	_	_
2	barons	_	NOUN	NOMcom	_	1	appos	_	_
3	dist	_	VERB	VERcjg	_	12	parataxis	_	_
4	li	_	DET	DETdef	_	5	det	_	_
5	emperere	_	NOUN	NOMcom	_	3	nsubj	_	_
6	Carles	_	PROPN	NOMpro	_	5	appos	_	_
7	Li	_	DET	DETdef	_	8	det	_	_
8	reis	_	NOUN	NOMcom	_	12	nsubj	_	_
9	Marsilie	_	PROPN	NOMpro	_	8	appos	_	_
10	m'	_	PRON	PROper	_	12	iobj	_	_
11	ad	_	VERB	VERcjg	_	12	aux	_	_
12	tramis	_	VERB	VERppe	_	0	root	_	_
13	ses	_	DET	DETpos	_	14	det	_	_
14	messages	_	NOUN	NOMcom	_	12	obj	_	_

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:14 CET -->
