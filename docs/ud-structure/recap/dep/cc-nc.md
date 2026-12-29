# `cc:nc` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/cc.html)

## UD General Definition

*Language-specific subtype of universal relation **`cc`** (coordinating conjunction) — not defined as a separate universal page in UD General ([`cc` in UD General ↗](https://universaldependencies.org/u/dep/cc.html)).*

> A `cc` is the relation between a conjunct and
> an associated [coordinating conjunction](../pos/CCONJ).

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/14-syntactic-relations?id=q18-regional-and-historical-extensions">18. Regional, historical &amp; morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)</a> <em>(3.4 Syntactic relations)</em></li></ul></div>

**Documented in 2/14 curated varieties**: [`fro`](/languages/fro/dep/cc-nc), [`frm`](/languages/frm/dep/cc-nc)

No dedicated `dep/cc-nc.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Old French** | `fro` | Tier 3 | coordinated conjunct : non coordonant | 139 | 1 | [`fro/dep/cc-nc`](/languages/fro/dep/cc-nc) |
| **Middle French** | `frm` | Tier 3 | coordinated conjunct : non coordonant | 169 | 1 | [`frm/dep/cc-nc`](/languages/frm/dep/cc-nc) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/cc-nc.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/cc-nc.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Old French (<code>fro</code>)</strong> — 132 words</summary>

*Shortdef: coordinated conjunct : non coordonant* · [Open original page](/languages/fro/dep/cc-nc)

The `cc:nc` relation concerns coordinating conjunctions that do not actually have a coordinating job.

It is often the case at the beginning of the sentence, and for the first element of a polysyndeton.

```conllu
**visual-style 3 1 nsubj	color:blue**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	Et	_	CCONJ	CONcoo	_	4	cc:nc	_	_
2	li	_	DET	DETdef	_	3	det	_	_
3	rois	_	NOUN	NOMcom	_	4	nsubj	_	_
4	live	_	VERB	VERcjg	_	0	root	_	_
5	a	_	ADP	PRE	_	7	case	_	_
6	mie	_	ADJ	ADJqua	_	7	amod	_	_
7	nuit	_	NOUN	NOMcom	_	4	obl	_	_

```

</details>

<details open>
<summary><strong>Middle French (<code>frm</code>)</strong> — 162 words</summary>

*Shortdef: coordinated conjunct : non coordonant* · [Open original page](/languages/frm/dep/cc-nc)

The `cc:nc` relation concerns coordinating conjunctions that do not actually have a coordinating job.

It is often the case at the beginning of the sentence, and for the first element of a polysyndeton.

```conllu
**visual-style 3 1 nsubj	color:blue**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	et	et	CCONJ	CONcoo	_	5	cc:nc	_	_
2	de	de	ADP	PRE	_	3	case	_	_
3	puis	puis	ADV	ADVgen	_	5	advmod	_	_
4	fu	être	AUX	VERcjg	VerbForm=Fin	5	cop	_	_
5	femme	femme	NOUN	NOMcom	_	0	root	_	_
6	du	de.le	ADP	PRE.DETdef	_	7	case:det	_	_
7	duc	duc1	NOUN	NOMcom	_	5	nmod	_	_
8	de	de	ADP	PRE	_	9	case	_	_
9	Bar	Bar	PROPN	NOMpro	_	7	nmod	_	SpaceAfter=No
10	.	.	PUNCT	PONfrt	_	5	punct	_	_

```

</details>

</details>
