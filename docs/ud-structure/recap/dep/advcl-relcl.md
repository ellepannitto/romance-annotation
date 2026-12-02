# `advcl:relcl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/advcl-relcl.html)

## UD General Definition

**`advcl:relcl`** — *adverbial relative clause modifier* ([UD General ↗](https://universaldependencies.org/u/dep/advcl-relcl.html))

> This relation applies to a relative clause that modifies a clause (as opposed to typical relative clauses, which are adnominal and use `acl:relcl`).
>
> For example, the antecedent is a clause in:

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q11-relative-clauses">11. Relative clauses (acl:relcl &amp; *:relcl extensions)</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/advcl-relcl), [`lij`](/languages/lij/dep/advcl-relcl)

No dedicated `dep/advcl-relcl.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | adverbial relative clause modifier | 59 | 1 | [`it/dep/advcl-relcl`](/languages/it/dep/advcl-relcl) |
| **Ligurian** | `lij` | Tier 2 | adverbial relative clause | 373 | 3 | [`lij/dep/advcl-relcl`](/languages/lij/dep/advcl-relcl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/advcl-relcl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/advcl-relcl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 56 words</summary>

*Shortdef: adverbial relative clause modifier* · [Open original page](/languages/it/dep/advcl-relcl)

This relation applies to relative clauses that modify a clause (as opposed to typical relative clauses, which are adnominal and use <code>acl:relcl</code>)

```sdparse
Così ancor su per la strema testa di quel settimo cerchio tutto solo andai , dove sedea la gente mesta .
advcl:relcl(andai, sedea)
```

</details>

<details open>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 367 words</summary>

*Shortdef: adverbial relative clause* · [Open original page](/languages/lij/dep/advcl-relcl)

The `advcl:relcl` relation is used for relatives modifying a whole clause, free relatives headed by a relative adverb such as _donde_ “where”, and finite relative clauses in copular clefts.

```conllu
1	a	o	PRON	_	_	2	nsubj	_	Gloss=she
2	stà	stâ	VERB	_	_	0	root	_	Gloss=lives
3	de	de	ADP	_	_	4	case	_	Gloss=at
4	casa	casa	NOUN	_	_	2	obl	_	Gloss=home
5	dond’	donde	ADV	_	_	2	advmod	_	Gloss=where|SpaceAfter=No
6	a	o	PRON	_	_	7	nsubj	_	Gloss=she
7	travaggia	travaggiâ	VERB	_	_	5	advcl:relcl	_	Gloss=works

```

Here _dond’_ “where” functions as a locative expression in the main clause, and _a travaggia_ “she works” is the relative clause modifying it.

In the cleft below, _pe quello_ “for that reason” is the focus: the pronoun _quello_ heads the copular clause, and _che_ is a subordinator ([`mark`](https://universaldependencies.org/u/dep/mark.html)).

```conllu
1	l’	l'	PART	_	_	4	dep	_	SpaceAfter=No
2	é	ëse	AUX	_	_	4	cop	_	Gloss=is
3	pe	pe	ADP	_	_	4	case	_	Gloss=for
4	quello	quello	PRON	_	_	0	root	_	Gloss=that
5	che	che	SCONJ	_	_	7	mark	_	Gloss=that
6	son	ëse	AUX	_	_	7	aux	_	Gloss=I-have
7	vegnuo	vegnî	VERB	_	_	4	advcl:relcl	_	Gloss=come

```

<a id="locative-predicate"></a>

In _son tutti lì che te çercan_ “they are all there looking for you”, the clause _che te çercan_, by contrast, expresses an accompanying activity and takes [`advcl`](https://universaldependencies.org/u/dep/advcl.html). The locative predicate _lì_ “there” heads the clause, with _son_ “(they) are” attached as [`cop`](https://universaldependencies.org/languages/lij/dep/cop).

```conllu
1	son	ëse	AUX	_	_	3	cop	_	Gloss=They-are
2	tutti	tutto	PRON	_	_	3	nsubj	_	Gloss=all
3	lì	lì	ADV	_	_	0	root	_	Gloss=there
4	che	che	SCONJ	_	_	6	mark	_	Gloss=who
5	te	te	PRON	_	_	6	obj	_	Gloss=you
6	çercan	çercâ	VERB	_	_	3	advcl	_	Gloss=are-looking-for

```

In interrogative complements such as _no sò dond’o stà de casa_ “I do not know where he lives”, the subordinate predicate takes [`ccomp`](https://universaldependencies.org/u/dep/ccomp.html) and the interrogative word attaches inside its clause.

</details>

</details>
