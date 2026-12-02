# `mark` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/mark.html)

## UD General Definition

**`mark`** — *marker* ([UD General ↗](https://universaldependencies.org/u/dep/mark.html))

> A marker is the word marking a clause as subordinate to
> another clause. For a [complement clause](ccomp), this is words like [en] _that_
> or _whether._ For an [adverbial clause](advcl), the marker is typically a
> [subordinating conjunction](../pos/SCONJ) like [en] _while_ or _although._ The marker is a dependent of the
> subordinate clause head. In a [relative clause](https://universaldependencies.org/u/../overview/complex-syntax.html), it is a normally uninflected word, which simply introduces a relative clause, such as [he] _še_. (In this last use, one needs to distinguish between relative clause markers, which are `mark`, from relative pronouns such as [en] _who_ or _that_, which fill a regular verbal argument or modifier grammatical relation.)

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/mark), [`fr`](/languages/fr/dep/mark), [`it`](/languages/it/dep/mark), [`pt`](/languages/pt/dep/mark), [`ro`](/languages/ro/dep/mark), [`fro`](/languages/fro/dep/mark)

No dedicated `dep/mark.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | marker | 78 | 1 | [`es/dep/mark`](/languages/es/dep/mark) |
| **French** | `fr` | Tier 1 | marker | 270 | 6 | [`fr/dep/mark`](/languages/fr/dep/mark) |
| **Italian** | `it` | Tier 1 | marker | 133 | 4 | [`it/dep/mark`](/languages/it/dep/mark) |
| **Portuguese** | `pt` | Tier 1 | marker | 156 | 2 | [`pt/dep/mark`](/languages/pt/dep/mark) |
| **Romanian** | `ro` | Tier 1 | marker | 52 | 2 | [`ro/dep/mark`](/languages/ro/dep/mark) |
| **Old French** | `fro` | Tier 3 | marker | 213 | 2 | [`fro/dep/mark`](/languages/fro/dep/mark) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/mark.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/mark.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 72 words</summary>

*Shortdef: marker* · [Open original page](/languages/es/dep/mark)

A marker is the word introducing a finite clause subordinate to another clause. For a complement clause, this will typically be "que" or "si". For an adverbial clause, the marker is typically a preposition like "mientras" or "aunque". The mark is a dependent of the subordinate clause head.

```sdparse
Escuchan música mientras comen . \n They listen to music while they eat .
mark(comen, mientras)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 259 words</summary>

*Shortdef: marker* · [Open original page](/languages/fr/dep/mark)

A marker is the word introducing a clause subordinate to another clause.
The marker is a dependent of the subordinate clause head.

```sdparse
Il dit que tu aimes nager \n He says that you like to swim
mark(aimes, que)
```

```sdparse
S' il pleut , on sera mouillé \n If it rains, we will get wet
mark(pleut, S')
```

Prepositions introducing infinitives are also analyzed as `mark`.

```sdparse
Il faut arriver tôt pour avoir de la place \n One needs to get there early to have a seat
mark(avoir, pour)
```

Here are some examples from **UD_French-Spoken**:

```sdparse
il faudra que les parents l' acceptent \n the parents will have to accept it
mark(acceptent,que)
```

```sdparse
on n' arrive plus à maintenir des clientèles \n we can't manage to keep the customers anymore
mark(maintenir,à)
```

Note that in the phrase _dès que_, _que_ is considered as a marker by **UD_French-Spoken** (and not analyzed with [`fixed`](https://universaldependencies.org/languages/fr/dep/fixed) as it may be done in other corpora of the French treebank).
_dès_ is thus analyzed as a preposition, dependent of the finite verb of the clause.
The fact that the clause following the _dès_ can commute with a simple nominal phrase justifies this analysis.
For instance, in the following example, _que son mari est arrivé_ (in _dès que son mari est arrivé_) can commute with _son arrivée_ (_dès son arrivée_).

```sdparse
Muriel a quitté la pièce dès que son mari est arrivé . \n Muriel left the room as soon as her husband arrived.
mark(arrivé,que)
mark(arrivé,dès)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 124 words</summary>

*Shortdef: marker* · [Open original page](/languages/it/dep/mark)

A marker is the word introducing a finite clause subordinate to another clause. Similar to <code>case</code>, it can be a preposition, a subordinate conjunction or an adverb. Unlike <code>case</code> though, it introduces clauses, not complements. The <code>mark</code> element is a dependent of the subordinate clause head.

```sdparse
Bossi quando parla si copre di ridicolo, dovrebbe bastare questo a punirlo . 
mark(parla, quando)
mark(punirlo, a)
```
```sdparse
Abbiamo cercato di presentare una interpretazione diversa. 
mark(presentare, di)
```
```sdparse
Nessuno può essere obbligato se non per disposizione di legge .
mark(disposizione, se)
```

It is used also on the head of <code>mwe</code> relations when they refer to verbs.

```sdparse
Prima di gettarsi in mare . 
mark(gettarsi, Prima)
fixed(Prima, di)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 149 words</summary>

*Shortdef: marker* · [Open original page](/languages/pt/dep/mark)

A marker is the word introducing a finite clause subordinate to
another clause. For a [complement clause](ccomp), this is words like  _que_
or _se._ For an [adverbial clause](advcl), the marker is typically a
[subordinating conjunction](../pos/SCONJ) like _enquanto_ or _embora._ The mark is a dependent of the
subordinate clause head. In a relative clause, it is a normally uninflected word, which simply introduces a relative clause, such as _que_. In this last use, one needs to distinguish between relative clause markers, which are `mark` from relative pronouns, which fill a regular verbal argument or modifier grammatical relation.

```sdparse
Era de facto por ali que começava a surgir perigo
mark(surgir, que)
```

Note that this relation holds between the marker and the head of the subordinate clause, which can be a non verbal element.

```sdparse
Sugere ainda que seja elaborada uma circular
mark(elaborada, que)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 47 words</summary>

*Shortdef: marker* · [Open original page](/languages/ro/dep/mark)

A marker is the word introducing a finite clause subordinate to another clause:

```sdparse
Văd că plouă . \n See-I that rains .
mark(plouă, că)
```

```sdparse
Vin , dacă pot . \n Come-I , if can-I .
mark(pot, dacă)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 196 words</summary>

*Shortdef: marker* · [Open original page](/languages/fro/dep/mark)

A marker, `mark`, is the word introducing a finite clause subordinate to another clause,  the mark is a dependent of the subordinate clause head.


```conllu
**visual-style 7 4 mark	color:blue**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	Jo	_	PRON	PROper	_	3	nsubj	_	_
2	vos	_	PRON	PROper	_	3	iobj	_	_
3	cumant	_	VERB	VERcjg	_	0	root	_	_
4	qu'	_	SCONJ	CONsub	_	7	mark	_	_
5	en	_	ADP	PRE	_	6	case	_	_
6	Sarraguce	_	PROPN	NOMpro	_	7	obl	_	_
7	algez	_	VERB	VERcjg	_	3	ccomp	_	_

```

If the word introducing a non finite clause is a preposition, this word is `mark`, and not `case`.

```conllu
**visual-style 7 4 mark	color:blue**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	si	_	ADV	ADVgen	_	2	advmod	_	_
2	cumencet	_	VERB	VERcjg	_	0	root	_	_
3	a	_	ADP	PRE	_	4	mark	_	_
4	penser	_	VERB	VERinf	_	2	xcomp	_	_

```

</details>

</details>
