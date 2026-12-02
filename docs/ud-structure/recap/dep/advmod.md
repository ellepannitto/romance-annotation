# `advmod` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/advmod.html)

## UD General Definition

**`advmod`** — *adverbial modifier* ([UD General ↗](https://universaldependencies.org/u/dep/advmod.html))

> An adverbial modifier of a word is a (non-clausal) [adverb](https://universaldependencies.org/u/pos/ADV.html)
> or adverbial phrase that serves to modify a predicate or a modifier word.
>
> In some situations in some languages, a limited set of adverbs can also
> modify nominals (e.g., _<b>only</b> on Monday_). The `advmod` relation or
> its subtype has to be used in such cases, too (see also `advmod:emph`).
>
>
> Note that in some grammatical traditions, the term _adverbial modifier_ covers
> constituents that function like adverbs regardless whether they are realized
> by adverbs, adpositional phrases, or nouns in particular morphological
> [cases](https://universaldependencies.org/u/feat/Case.html).
> We differentiate adverbials realized as adverbs _(advmod)_ and
> adverbials realized by noun phrases or adpositional phrases
> (`obl`). However, we do not differentiate between modifiers of predicates
> (adverbials in a narrow sense) and modifiers of other modifier words like
> adjectives or adverbs (sometime called qualifiers). These functions are all
> subsumed under `advmod`.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/advmod), [`fr`](/languages/fr/dep/advmod), [`it`](/languages/it/dep/advmod), [`pt`](/languages/pt/dep/advmod), [`ro`](/languages/ro/dep/advmod), [`fro`](/languages/fro/dep/advmod)

No dedicated `dep/advmod.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | adverbial modifier | 52 | 1 | [`es/dep/advmod`](/languages/es/dep/advmod) |
| **French** | `fr` | Tier 1 | adverbial modifier | 119 | 5 | [`fr/dep/advmod`](/languages/fr/dep/advmod) |
| **Italian** | `it` | Tier 1 | adverbial modifier | 233 | 9 | [`it/dep/advmod`](/languages/it/dep/advmod) |
| **Portuguese** | `pt` | Tier 1 | adverbial modifier | 145 | 3 | [`pt/dep/advmod`](/languages/pt/dep/advmod) |
| **Romanian** | `ro` | Tier 1 | adverbial modifier | 81 | 2 | [`ro/dep/advmod`](/languages/ro/dep/advmod) |
| **Old French** | `fro` | Tier 3 | adverbial modifier | 318 | 3 | [`fro/dep/advmod`](/languages/fro/dep/advmod) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/advmod.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/advmod.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 47 words</summary>

*Shortdef: adverbial modifier* · [Open original page](/languages/es/dep/advmod)

An adverbial modifier of a word is a (non-clausal) adverb or adverbial phrase (ADVP) that serves to modify the meaning of the word.

```sdparse
Pedro habla demasiado rápido . \n Pedro speaks too fast .
advmod(habla, rápido)
advmod(rápido, demasiado)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 110 words</summary>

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

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 220 words</summary>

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

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 138 words</summary>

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

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 75 words</summary>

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

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 291 words</summary>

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

</details>

</details>
