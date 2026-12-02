<!-- Editable language-specific texts for `dep/amod` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: adjectival modifier* · [Open original page](/languages/es/dep/amod)

An adjectival modifier of an NP is any adjectival phrase that serves to modify the meaning of the NP.

```sdparse
Encuentran materiales peligrosos .
amod(materiales, peligrosos)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:20 CET -->

## French (`fr`)

*Shortdef: adjectival modifier* · [Open original page](/languages/fr/dep/amod)

An adjectival modifier of a nominal is any adjectival phrase that serves to modify the meaning of the nominal head.

```sdparse
Marc boit du vin rouge \n Marc drinks red wine
amod(vin, rouge)
```

Here are a few examples from **UD_French-Spoken**:

```sdparse
ah moi je suis une fille extrêmement pudique \n well I'm an extremely modest girl
amod(fille, pudique)
```

```sdparse
on vit vraiment dans un petit microcosme \n we truly live in a small microcosm
amod(microcosme, petit)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:20 CET -->

## Italian (`it`)

*Shortdef: adjectival modifier* · [Open original page](/languages/it/dep/amod)

An adjectival modifier is any adjective that serves to modify the meaning of a nominal head. In Italian, adjectival modifiers can occur both in pre- and post-nominal position. Note that in Italian the class of adjectives also includes ordinal numerals which thus can be adjectival modifiers (always depending on the context). Adjectives can be found as modifiers of nouns, verbs, pronouns, adverbs and other adjectives. 

```sdparse
la magistratura/NOUN militare
amod(magistratura, militare)
```
```sdparse
i prossimi giorni/NOUN
amod(giorni, prossimi)
```
```sdparse
la prima segnalazione/NOUN
amod(segnalazione, prima)
```
```sdparse
Qualcun/PRON altro/ADJ 
amod(Qualcun, altro)
```
```sdparse
Lasciato/VERB solo/ADJ 
amod(Lasciato, solo)
```
```sdparse
adottare principi/NOUN il più/ADV possibile/ADJ semplici/ADJ 
amod(semplici, possibile)
amod(principi, semplici)
advmod(possibile, più)
```

There are no instances of adjectives as sentence root in Italian, unless they are part of a verbal predicate with the verb *essere* as copula. 

```sdparse
ROOT I magistrati sono inamovibili/ADJ .
root(ROOT, inamovibili)
cop(inamovibili, sono)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:20 CET -->

## Portuguese (`pt`)

*Shortdef: adjectival modifier* · [Open original page](/languages/pt/dep/amod)

An adjectival modifier of a noun is any adjectival phrase that serves
to modify the meaning of the noun. This relation is universal.

```sdparse
Desde o último dia 13, «Confissões de Adolescente» pode ser vista pelos teens portugueses.
amod(dia, último)
```

```sdparse
"Câmera Manchete" é o nome do novo programa jornalístico.
amod(programa, jornalístico)
amod(programa, novo)
```

```sdparse
Na época, o então ministro da Fazenda, Fernando Henrique Cardoso, fez um pronunciamento em cadeia nacional.
amod(ministro, então)
amod (cadeia, nacional)
```

Note that in the last example, "então" behaves as an adjective
(denotes "o atual ministro").

Note that "Confissões de Adolescente" and "ministro da Fazenda" are
multi word expressions and therefore "de Adolescente" and "da Fazenda"
are part of the mwe token in the current version of Portuguese corpus,
so they do not hold the `amod` relation.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:20 CET -->

## Romanian (`ro`)

*Shortdef: adjectival modifier* · [Open original page](/languages/ro/dep/amod)

An adjectival modifier of a noun is any adjectival phrase that serves to modify the meaning of the noun.

```sdparse
Sunt o persoană timidă . \n Am a person shy . (I am a shy person .)
amod(persoană, timidă)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:20 CET -->

## Old French (`fro`)

*Shortdef: adjectival modifier* · [Open original page](/languages/fro/dep/amod)

An adjectival modifier of a noun, `amod`, is any adjectival phrase that serves to modify the meaning of the noun.

```conllu
**visual-style 6 7 amod	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	Tenez	_	VERB	VERcjg	_	0	root	_	_
2	les	_	DET	DETdef	_	3	det	_	_
3	clefs	_	NOUN	NOMcom	_	1	obj	_	_
4	de	_	ADP	PRE	_	6	case	_	_
5	ceste	_	DET	DETdem	_	6	det	_	_
6	citet	_	NOUN	NOMcom	_	3	nmod	_	_
7	large	_	ADJ	ADJqua	_	6	amod	_	_

```


```conllu
**visual-style 5 4 amod	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Si	_	ADV	ADVgen	_	2	advmod	_	_
2	remeindreient	_	VERB	VERcjg	_	0	root	_	_
3	les	_	DET	DETdef	_	5	det	_	_
4	merveilluses	_	ADJ	ADJqua	_	5	amod	_	_
5	oz	_	NOUN	NOMcom	_	2	nsubj	_	_

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:20 CET -->
