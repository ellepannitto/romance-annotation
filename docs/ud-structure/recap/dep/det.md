# `det` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/det.html)

## UD General Definition

**`det`** — *determiner* ([UD General ↗](https://universaldependencies.org/u/dep/det.html))

> The relation determiner (`det`) holds between a nominal head and its
> [determiner](https://universaldependencies.org/u/pos/DET.html). Most commonly, a word of POS `DET` will have the relation `det` and vice versa. The known exceptions at present are:
>
> * In some of the datasets, a possessive determiner like [en] _my_ is currently given the POS tag `DET` but the relation `nmod`, so that it is parallel with other possessive constructions. This is not yet completely parallel across languages; in some languages, it is much more clear than in English how possessive determiners relate to adjectives, and the `nmod` relation is out of question.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q08-possessives-det">08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)</a></li></ul></div>

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/det), [`fr`](/languages/fr/dep/det), [`it`](/languages/it/dep/det), [`pt`](/languages/pt/dep/det), [`ro`](/languages/ro/dep/det), [`fro`](/languages/fro/dep/det)

No dedicated `dep/det.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | determiner | 38 | 1 | [`es/dep/det`](/languages/es/dep/det) |
| **French** | `fr` | Tier 1 | determiner | 108 | 4 | [`fr/dep/det`](/languages/fr/dep/det) |
| **Italian** | `it` | Tier 1 | determiner | 84 | 3 | [`it/dep/det`](/languages/it/dep/det) |
| **Portuguese** | `pt` | Tier 1 | determiner | 84 | 3 | [`pt/dep/det`](/languages/pt/dep/det) |
| **Romanian** | `ro` | Tier 1 | determiner | 52 | 2 | [`ro/dep/det`](/languages/ro/dep/det) |
| **Old French** | `fro` | Tier 3 | determiner | 259 | 3 | [`fro/dep/det`](/languages/fro/dep/det) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/det.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/det.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 32 words</summary>

*Shortdef: determiner* · [Open original page](/languages/es/dep/det)

This document is a stub for the language-specific documentation
for `det`.


```sdparse
Esta moneda está sucia . \n This coin is dirty .
dep(moneda, está)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 99 words</summary>

*Shortdef: determiner* · [Open original page](/languages/fr/dep/det)

A determiner is the relation between the head of a nominal phrase and its determiner.

```sdparse
Les fleurs sont magnifiques \n The flowers are beautiful
det(fleurs, Les)
```

```sdparse
Quel livre préfères-tu ? \n Which book do you prefer ?
det(livre, Quel)
```

```sdparse
donc la vigilance sera accrue à ce moment -là \n so there will be increased vigilance at that time
det(vigilance,la)
det(moment,ce)
```

Possessive determiners are marked as `det` in French (unlike the English data whet the [`nmod:poss`](https://universaldependencies.org/languages/fr/dep/nmod) relation is used):

```sdparse
Mon ami  \n My friend
det(ami, Mon)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 76 words</summary>

*Shortdef: determiner* · [Open original page](/languages/it/dep/det)

The determiner relation holds between a nominal head and its determiner.  
The dependent of a determiner relation is always a word of POS <code>DET</code>. If a POS <code>DET</code> word appears before another determiner, then it is marked as [`det:predet`](https://universaldependencies.org/languages/it/dep/det-predet).

```sdparse
Alcune chiamate partirono da il Quirinale . 
det(chiamate, Alcune)
det(Quirinale, il)
```
```sdparse
E' finita la guerra ? 
det(guerra, la)
```
```sdparse
Casi di questo genere . 
det(genere, questo)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 76 words</summary>

*Shortdef: determiner* · [Open original page](/languages/pt/dep/det)

The relation determiner (`det`) holds between a nominal head and its
[determiner](u-pos/DET). Most commonly, a word of POS `DET` will have the relation `det` and vice versa. It is a universal relation.

```sdparse
Meu passado muito me orgulha
det(passado, meu)
```

```sdparse
Meu intuito é tentar entender que papel teve a imprensa nessa história.
det(intuito, meu)
det(impressa, a)
det(história, essa)
```

```sdparse
Outros três suspeitos estão foragidos.
det(suspeitos, outros)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 45 words</summary>

*Shortdef: determiner* · [Open original page](/languages/ro/dep/det)

The relation determiner (`det`) holds between a nominal head and its determiner:

```sdparse
Am văzut un okapi . \n Have-I seen an okapi .
det(okapi, un)
```

```sdparse
Spune-i lui Ion . \n Tell-him the-Dative  John.
det(Ion, lui)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 233 words</summary>

*Shortdef: determiner* · [Open original page](/languages/fro/dep/det)

The relation determiner (`det`) holds between a nominal head and its determiner.

```conllu
**visual-style 3 2 det	color:blue**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	dist	_	VERB	VERcjg	_	0	root	_	_
2	li	_	DET	DETdef	_	3	det	_	_
3	hermites	_	NOUN	NOMcom	_	1	nsubj	_	_

```

These determiners can be possessive or demonstrative.

```conllu
**visual-style 2 1 det	color:blue**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
1	Son	_	DET	DETpos	_	2	det	_	_
2	forestier	_	NOUN	NOMcom	_	3	obj	_	_
3	apele	_	VERB	VERcjg	_	0	root	_	_
4	en	_	ADP	PRE	_	5	case	_	_
5	erre	_	NOUN	NOMcom	_	3	obl	_	_

```

In case of complex determiner, there are two `det` relations.

```conllu
**visual-style 3 2 det	color:blue**
**visual-style 3 1 det	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
1	Tut	_	DET	DETind	_	3	det	_	_
2	li	_	DET	DETdef	_	3	det	_	_
3	païs	_	NOUN	NOMcom	_	4	nsubj	_	_
4	en	_	ADV	PROadv	_	4	advmod	_	_
5	reluist	_	VERB	VERcjg	_	0	root	_	_

```

</details>

</details>
