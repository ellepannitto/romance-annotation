# `fixed` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/fixed.html)

## UD General Definition

**`fixed`** — *fixed multiword expression* ([UD General ↗](https://universaldependencies.org/u/dep/fixed.html))

> The `fixed` relation is used for certain fixed grammaticized expressions. Such expressions tend to behave like function words. For example, _<b>in spite of</b>_ is a fixed expression functioning as a preposition in English; _<b>bien que</b>_ ('although', lit. 'well that') functions as a subordinating conjunction in French; and _<b>vare sig</b>_ ('either', lit. 'be itself') functions as a (pre)conjunction in Swedish.
> The scope of `fixed` MWEs corresponds roughly to the *fixed expressions* category of [Sag et al.](https://dr.ntu.edu.sg/bitstream/10356/79581/1/2002-cicling-mwe.pdf) and should not be used for multiword expressions that are morphosyntactically flexible.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q15-mwe-and-divergent-relations">15. MWEs &amp; inconsistently used relations (fixed, flat, compound, appos, list, dislocated)</a></li></ul></div>

**Documented in 4/14 curated varieties**: [`fr`](/languages/fr/dep/fixed), [`it`](/languages/it/dep/fixed), [`pt`](/languages/pt/dep/fixed), [`lij`](/languages/lij/dep/fixed)

No dedicated `dep/fixed.md` page in: `ca`, `es`, `gl`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | fixed | 234 | 4 | [`fr/dep/fixed`](/languages/fr/dep/fixed) |
| **Italian** | `it` | Tier 1 | multi-word expression | 168 | 6 | [`it/dep/fixed`](/languages/it/dep/fixed) |
| **Portuguese** | `pt` | Tier 1 | fixed multi-word expression | 148 | 3 | [`pt/dep/fixed`](/languages/pt/dep/fixed) |
| **Ligurian** | `lij` | Tier 2 | fixed multiword expression | 1,007 | 8 | [`lij/dep/fixed`](/languages/lij/dep/fixed) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/fixed.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/fixed.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 225 words</summary>

*Shortdef: fixed* · [Open original page](/languages/fr/dep/fixed)

The `fixed` relation is one of the three relations for multiword expressions (MWEs) (the other two being [`flat`](https://universaldependencies.org/languages/fr/dep/flat) and [`compound`](https://universaldependencies.org/languages/fr/dep/compound)).
It is used for certain fixed grammaticized expressions that behave like function words or short adverbials.
Fixed MWEs are annotated in a flat structure, where all subsequent words in the expression are attached to the first one using the fixed label.

```sdparse
Marie était malade mais elle est quand même venue . \n Marie was sick but she came anyway.
fixed(quand, même)
advmod(venue, quand)
```

```sdparse
Je suis sûre d'avoir vu Paul à Paris alors qu' il est censé être à Dubai ! \n I'm sure I've seen Paul in Paris but he's supposed to be in Dubai!
fixed(alors,qu')
mark(censé,alors)
```

_il y a_ corresponds to two frozen expressions: a particular marker of clefting (_il y a trois livres sur la table_) and an adposition (_Paul est arrivé il y a trois jours_).
The first is syntactically regular and is analyzed with regular relations.
The second is syntactically deviant and is analyzed with _fixed_:

```sdparse
Il y a trois livres sur la table. \n There are three books on the table.
expl:subj(a, Il)
iobj(a, y)
```

```sdparse
Paul est arrivé il y a trois jours . \n Paul arrived three days ago.
fixed(il, y)
fixed(il, a)
case(jours, il)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 158 words</summary>

*Shortdef: multi-word expression* · [Open original page](/languages/it/dep/fixed)

The <code>fixed</code> relation is one of the three relations for multiword expressions (MWEs)
(the other two being [`flat`](https://universaldependencies.org/languages/it/dep/flat) and [`compound`](https://universaldependencies.org/languages/it/dep/compound)). 
It is used for certain fixed grammaticized expressions that behave
like function words or short adverbials.
Any grammatical class can take part in a multiword expression, but usually they are a combination of adverbials and prepositions (usually *a* or *di*).

Some of the most common <code>fixed</code> cases for Italian are listed in the examples below.

```sdparse
Oltre a le tradizionali uniformi . 
fixed(Oltre, a)
```
```sdparse
Grazie a la moglie .
fixed(Grazie, a)
```
```sdparse
Fino a Forlì . 
fixed(Fino, a)
```
```sdparse
Vediamo prima di tutto i fatti . 
fixed(prima, di)
```
```sdparse
Pur se . 
fixed(Pur, se)
```

Fixed MWEs are annotated in a flat structure, where all subsequent words in the expression are attached to the first one.

```sdparse
Fino a quando . 
fixed(Fino, a)
fixed(Fino, quando)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 142 words</summary>

*Shortdef: fixed multi-word expression* · [Open original page](/languages/pt/dep/fixed)

The multi-word expression (modifier) relation is one of the three
relations ([`compound`](https://universaldependencies.org/languages/pt/dep/compound), `fixed`, [`flat`](https://universaldependencies.org/languages/pt/dep/flat)) for compounding.
It is used for certain fixed grammaticized expressions that behave
like function words or short adverbials.

The scope of `fixed` annotation corresponds roughly to the *fixed
expressions* category of
[Sag et al.](http://lingo.stanford.edu/pubs/WP-2001-03.pdf), but
excludes any relations in scope of [`flat`](https://universaldependencies.org/languages/pt/dep/flat) or [`compound`](https://universaldependencies.org/languages/pt/dep/compound).
Additionally, limited morphosyntactic variation may be allowed
for MWEs in exceptional cases.

```sdparse
fluido está para vítreo assim como viscoso está para translúcido
fixed(assim, como)
```

```sdparse
o que é mais 48,31 por cento
fixed(o, que)
fixed(por, cento)
```

```sdparse
todos os candidatos recebem os dois pontos
fixed(todos, os)
det(candidatos, todos)
```

Multiword expressions are annotated in a flat, head-initial structure,
in which all words in the expression modify the first one using the
`fixed` label.

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 994 words</summary>

*Shortdef: fixed multiword expression* · [Open original page](/languages/lij/dep/fixed)

The `fixed` relation is used for grammaticalised multiword expressions with no productive internal syntax. The expression’s external dependency relation and [`ExtPos`](https://universaldependencies.org/u/feat/ExtPos.html) feature are assigned to its first syntactic word; all remaining words attach directly to it with `fixed`. `ExtPos` records the category of the whole expression; individual words retain their own part-of-speech tags.

In _se veddemmo in sciâ terrassa_ “we (will) see each other on the terrace”, _in sce_ is a fixed prepositional expression. The article _a_ belongs to _terrassa_, although it forms the multiword token _sciâ_ with _sce_.

```conllu
1	se	se	PRON	_	_	2	obj	_	Gloss=each-other
2	veddemmo	vedde	VERB	_	_	0	root	_	Gloss=we-see
3	in	in	ADP	_	ExtPos=ADP	6	case	_	Gloss=on
4-5	sciâ	_	_	_	_	_	_	_	_
4	sce	sce	ADP	_	_	3	fixed	_	_
5	a	o	DET	_	_	6	det	_	Gloss=the
6	terrassa	terrassa	NOUN	_	_	2	obl	_	Gloss=terrace

```

In _ne veuggio a-o manco træ_ “I want least three of them”, both the article _o_ and the noun _manco_ belong to the fixed expression and attach directly to _à_.

```conllu
1	ne	ne	PRON	_	_	2	obl	_	Gloss=of-them
2	veuggio	voei	VERB	_	_	0	root	_	Gloss=I-want
3-4	a-o	_	_	_	_	_	_	_	_
3	à	à	ADP	_	ExtPos=ADV	6	advmod	_	Gloss=at
4	o	o	DET	_	_	3	fixed	_	_
5	manco	manco	NOUN	_	_	3	fixed	_	Gloss=least
6	træ	trei	NUM	_	_	2	obj	_	Gloss=three

```

**Examples**

The following list is non-exhaustive:

| `ExtPos` | Expressions |
|---|---|
| `ADP` | _in sce_, _fin à_, _apreuvo à_, _davanti à_, _insemme à_, _derê à_, _vexin à_, _in mezo à_, _fin da_, _in ponto_, _contra de_, _in cangio de_, _pe mezo de_, _à peto de_ |
| `ADV` | _a-o manco_, _in gio_, _e passa_, _ben ben_, _de ciù_, _de seguo_, _pe contra_, _de botto_, _pe de ciù_, _pe-o ciù_, _in de ciù_, _tutt’assemme_ |
| `AUX` | _apreuvo à_, _derê à_ (progressive); _in scî pissi de_ (“to be about to”) |
| `CCONJ` | _ò sæ_, _ciufito che_, _ciutòsto che_ |
| `PRON` | _ben ben_ (“much, many”) |
| `SCONJ` | _tanto che_, _dæto che_, _dòppo che_, _intanto che_, _sciben che_, _comme se_, _con tutto che_, _avanti de_, _za che_, _primma che_, _avanti che_, _sensa che_, _primma de_, _tòsto che_ |

The category depends on the expression’s use. _Apreuvo à_ and _derê à_ take `ExtPos=AUX` in progressive constructions and `ExtPos=ADP` before nominal complements. In _ean apreuvo à coxinâ_ “they were cooking”, both _ean_ and _apreuvo à_ attach to the infinitive with [`aux`](https://universaldependencies.org/u/dep/aux.html):

```conllu
1	ean	ëse	AUX	_	_	4	aux	_	Gloss=they-were
2	apreuvo	apreuvo	ADV	_	ExtPos=AUX	4	aux	_	Gloss=after
3	à	à	ADP	_	_	2	fixed	_	Gloss=to
4	coxinâ	coxinâ	VERB	_	_	0	root	_	Gloss=cook

```

The prospective _in scî pissi de_ “about to” has the same external relation. In _eimo in scî pissi de partî_ “we were about to leave”, _sce_, _i_, _pissi_ and _de_ all attach to _in_ with `fixed`, including the article inside _scî_:

```conllu
1	eimo	ëse	AUX	_	_	7	aux	_	Gloss=we-were
2	in	in	ADP	_	ExtPos=AUX	7	aux	_	Gloss=in
3-4	scî	_	_	_	_	_	_	_	_
3	sce	sce	ADP	_	_	2	fixed	_	Gloss=on
4	i	o	DET	_	_	2	fixed	_	Gloss=the
5	pissi	pisso	NOUN	_	_	2	fixed	_	Gloss=edges
6	de	de	ADP	_	_	2	fixed	_	Gloss=of
7	partî	partî	VERB	_	_	0	root	_	Gloss=leave

```

_Ben ben_ takes `ExtPos=PRON` when it heads a nominal expression, independently or with a _de_ complement: in _ben ben de çexe_ “many cherries”, _çexe_ attaches to the first _ben_ with [`nmod`](https://universaldependencies.org/u/dep/nmod.html). By contrast, _ben ben_ takes `ExtPos=ADV` when it modifies a verb, adjective or adverb.

**Compositional uses**

The same word sequence can be fixed in one context and compositional in another. In compositional uses, its words have separate syntactic roles and take ordinary dependency relations.

For instance, _tanto che_ is fixed when it means “while”, as in _mangio tanto che lezo_ “I eat while I read”:

```conllu
1	mangio	mangiâ	VERB	_	_	0	root	_	Gloss=I-eat
2	tanto	tanto	ADV	_	ExtPos=SCONJ	4	mark	_	Gloss=while
3	che	che	SCONJ	_	_	2	fixed	_	_
4	lezo	leze	VERB	_	_	1	advcl	_	Gloss=I-read

```

In _mangio mai tanto che vëgno grasso_ “I eat so much that I get fat”, by contrast, _tanto_ expresses quantity and modifies _mangio_ with [`advmod`](https://universaldependencies.org/u/dep/advmod.html). The result clause introduced by _che_ attaches to _tanto_ with [`advcl`](https://universaldependencies.org/u/dep/advcl.html).

```conllu
1	mangio	mangiâ	VERB	_	_	0	root	_	Gloss=I-eat
2	mai	mäi	ADV	_	_	3	advmod	_	Gloss=so
3	tanto	tanto	ADV	_	_	1	advmod	_	Gloss=much
4	che	che	SCONJ	_	_	5	mark	_	Gloss=that
5	vëgno	vegnî	VERB	_	_	3	advcl	_	Gloss=I-get
6	grasso	grasso	ADJ	_	_	5	xcomp	_	Gloss=fat

```

In _ti viviæ de ciù_ “you will live longer”, _de ciù_ forms a fixed adverbial:

```conllu
1	Ti	ti	PRON	_	_	2	nsubj	_	Gloss=you
2	viviæ	vive	VERB	_	_	0	root	_	Gloss=will-live
3	de	de	ADP	_	ExtPos=ADV	2	advmod	_	_
4	ciù	ciù	ADV	_	_	3	fixed	_	Gloss=longer

```

By contrast, in _e critiche de ciù governi_ “criticism from several governments”, _de_ introduces the noun phrase and _ciù_ “several” is a [`DET`](https://universaldependencies.org/languages/lij/pos/DET) modifying _governi_ with [`det`](https://universaldependencies.org/u/dep/det.html):

```conllu
1	e	o	DET	_	_	2	det	_	Gloss=the
2	critiche	critica	NOUN	_	_	0	root	_	Gloss=criticism
3	de	de	ADP	_	_	5	case	_	Gloss=from
4	ciù	ciù	DET	_	_	5	det	_	Gloss=several
5	governi	governo	NOUN	_	_	2	nmod	_	Gloss=governments

```

</details>

</details>
