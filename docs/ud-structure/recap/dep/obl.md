# `obl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/obl.html)

## UD General Definition

**`obl`** — *oblique nominal* ([UD General ↗](https://universaldependencies.org/u/dep/obl.html))

> The `obl` relation is used for a nominal dependent of a verbal, adjectival or adverbial expression or a nominal predication, with the nominal dependent functioning as a non-core (oblique) argument or modifier. (A nominal is any expression headed by a word tagged `NOUN`, `PRON` or `PROPN`, or some elliptical version of such an expression.)

**Documented in 4/14 curated varieties**: [`fr`](/languages/fr/dep/obl), [`it`](/languages/it/dep/obl), [`pt`](/languages/pt/dep/obl), [`fro`](/languages/fro/dep/obl)

No dedicated `dep/obl.md` page in: `ca`, `es`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | oblique nominal | 162 | 2 | [`fr/dep/obl`](/languages/fr/dep/obl) |
| **Italian** | `it` | Tier 1 | oblique nominal | 201 | 7 | [`it/dep/obl`](/languages/it/dep/obl) |
| **Portuguese** | `pt` | Tier 1 | oblique nominal | 87 | 1 | [`pt/dep/obl`](/languages/pt/dep/obl) |
| **Old French** | `fro` | Tier 3 | oblique nominal | 410 | 3 | [`fro/dep/obl`](/languages/fro/dep/obl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/obl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/obl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 156 words</summary>

*Shortdef: oblique nominal* · [Open original page](/languages/fr/dep/obl)

In UDv2, the `obl` relation is used for a nominal dependent of a verb.
However, this dependent is neither a subject (for which we use the [`nsubj`](https://universaldependencies.org/languages/fr/dep/nsubj) relation) nor a direct object (for which we use the [`obj`](https://universaldependencies.org/languages/fr/dep/obj) relation).

```sdparse
Sara donne une fleur à Tom . \n Sara gives a flower to Tom.
obl(donne, Tom)
case(Tom, à)
```

In **UD_French-Sequoia**, the `obl` relation is not used but it is replaced by [`obl:mod`](https://universaldependencies.org/languages/fr/dep/obl-mod) or [`obl:arg`](https://universaldependencies.org/languages/fr/dep/obl-arg).

In **UD_French-GSD**, the distinction `obl:mod` / `obl:arg` is not available everywhere, the `obl` relation is then used.

**UD_French-Spoken** uses the `obl:mod` relation when the dependent is a modifier of the verb and the [`obl:arg`](https://universaldependencies.org/languages/fr/dep/obl-arg) relation when the dependent is a core argument of the verb.

Here are a few examples:

```sdparse
Habituellement, Pierre mange une pomme à dix heures piles. \n Usually, Pierre eats an apple at ten o'clock.
obl:mod(mange, heures)
case(heures, à)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 190 words</summary>

*Shortdef: oblique nominal* · [Open original page](/languages/it/dep/obl)

The <code>obl</code> relation is used for a nominal (noun, pronoun, noun phrase), typically introduced by a preposition, functioning as a non-core (oblique) argument or adjunct. This means that it functionally corresponds to an adverbial attaching to a verb, adjective or other adverb.

```sdparse
È successo un quarto d'ora fa
obl(successo, quarto)
advmod(quarto, fa)
```
```sdparse
Con legge ordinaria sono stabilite le altre norme necessarie. 
obl(stabilite, legge)
case(legge, Con)
```
```sdparse
Ci arriva generalmente alla vigilia degli esami. 
obl(arriva, vigilia)
case(vigilia, alla)
```
```sdparse
Collocati in un deposito esterno al sito
obl(esterno, sito)
case(sito, al)
```

<code>obl</code> is also used for the agent of a passive verb with the subtype [`obl:agent`](https://universaldependencies.org/languages/it/dep/obl-agent):

```sdparse
La riunione è stata chiesta dagli stessi commissari 
obl:agent(chiesta, commissari)
case(commissari, dagli)
```
```sdparse
Qui solo due anni fa dominava il coprifuoco imposto dai soldati israeliani. 
obl(dominava, anni)
case(anni, fa)
obl:agent(imposto, soldati)
case(soldati, dai)
```

The relation <code>obl</code> does not cover nominal dependents of nouns and noun phrases, which are instead covered by the relation <code>nmod</code>:

```sdparse
La sperimentazione dell' atomica ha cambiato il mondo per sempre. 
nmod(sperimentazione, atomica)
case(atomica, dell')
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 82 words</summary>

*Shortdef: oblique nominal* · [Open original page](/languages/pt/dep/obl)

In UD, the `obl` relation is used for a nominal dependent of a verb. 
However, this dependent is neither a subject (for which we use the [`nsubj`](https://universaldependencies.org/languages/pt/dep/nsubj) relation) nor a direct object (for which we use the [`obj`](https://universaldependencies.org/languages/pt/dep/obj) relation). The relation is specially useful for annotate the adjunct adverbials that are noun phrase or nouns:

```sdparse
Concentre-se nas suas aspirações e então siga com confiança na direção dos seus objetivos.
obl(siga, confiança)
case(confiança, com)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 388 words</summary>

*Shortdef: oblique nominal* · [Open original page](/languages/fro/dep/obl)

The `obl` relation is used for a nominal dependent (noun, pronoun, noun phrase) of a verb (or main predicate). 
This concerns different cases of prepositional groups, and more generally, it corresponds to an adverbial attaching to a verb, adjective or other adverb.

```conllu
**visual-style 1 5 obl	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
1	Vint	_	VERB	VERcjg	_	0	root	_	_
2	s'	_	PRON	PROper	_	1	expl	_	_
3	en	_	ADV	PROadv	_	1	advmod	_	_
4	al	_	ADP	PRE.DETdef	_	5	case	_	_
5	tabernacle	_	NOUN	NOMcom	_	1	obl	_	_

```


This relation is used when the dependent is a core argument of the verb, in the case of double object construction.

```conllu
**visual-style 3 5 obl	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	et	_	CCONJ	CONcoo	_	3	cc:nc	_	_
2	ele	_	PRON	PROper	_	3	nsubj	_	_
3	dunet	_	VERB	VERcjg	_	0	root	_	_
4	a	_	ADP	PRE	_	5	case	_	_
5	hume	_	NOUN	NOMcom	_	3	obl	_	_
6	ki	_	PRON	PROrel	_	8	nsubj	_	_
7	la	_	PRON	PROper	_	8	obj	_	_
8	portet	_	VERB	VERcjg	_	5	acl:relcl	_	_
9	sur	_	ADP	PRE	_	10	case	_	_
10	sei	_	PRON	PROper	_	8	obl	_	_
11	force	_	NOUN	NOMcom	_	3	obj	_	_
12	et	_	CCONJ	CONcoo	_	13	cc	_	_
13	vertut	_	NOUN	NOMcom	_	11	conj	_	_

```


It can also be used for temporal and locational nominal modifiers:

```conllu
**visual-style 3 7 obl	color:blue**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	si	_	ADV	ADVgen	_	3	advmod	_	_
2	la	_	PRON	PROper	_	3	obj	_	_
3	trovet	_	VERB	VERcjg	_	0	root	_	_
4	l'	_	DET	DETdef	_	5	det	_	_
5	um	_	PRON	PROind	_	3	nsubj	_	_
6	en	_	ADP	PRE	_	7	case	_	_
7	Indie	_	PROPN	NOMpro	_	3	obl	_	_

```

</details>

</details>
