# `discourse:enunc` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/discourse.html)

## UD General Definition

*Language-specific subtype of universal relation **`discourse`** (discourse element) — not defined as a separate universal page in UD General ([`discourse` in UD General ↗](https://universaldependencies.org/u/dep/discourse.html)).*

> The `discourse` relation is used for discourse expressions and markers with grammatical properties
> that distinguish them from expressions appearing in typical syntagmatic relations
> (like `advmod`, `obl`, `advcl`, `parataxis`, `vocative`, etc.).
> Most centrally this includes:
>
> * [interjections](https://universaldependencies.org/u/pos/INTJ.html): expressive words (_oh_, _Welcome_), feedback markers (_yes_, _uh-huh_), fillers (_um_)
>   * [particles](https://universaldependencies.org/u/pos/PART.html) that cannot be classified as adverbs, adpositions, etc. in the language.
>     Such particles may carry a range of pragmatic meanings, including:
>       - question particles (Kʼicheʼ _la_, Mandarin _ne_)
>       - vocative particles (Arabic _ya_, Coptic/Greek _ō_)
>   * list enumerators (e.g. _1._, _(a)_ marking an item in a sequence)
>   * emojis/emoticons with an extra-syntactic expressive function
>
> [^1]: Bullets, by contrast, are considered [punctuation](https://universaldependencies.org/u/pos/PUNCT.html) and attach as `punct`.
>
> These discourse elements are attached to the head of the most relevant nearby unit, often a clause.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/14-syntactic-relations?id=q18-regional-and-historical-extensions">18. Regional, historical &amp; morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)</a> <em>(3.4 Syntactic relations)</em></li></ul></div>

**Documented in 2/14 curated varieties**: [`oc`](/languages/oc/dep/discourse-enunc), [`pro`](/languages/pro/dep/discourse-enunc)

No dedicated `dep/discourse-enunc.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `sc`, `scn`, `fro`, `frm`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Occitan** | `oc` | Tier 2 | enunciative particle | 294 | 1 | [`oc/dep/discourse-enunc`](/languages/oc/dep/discourse-enunc) |
| **Old Occitan** | `pro` | Tier 3 | enunciative particle | 193 | 2 | [`pro/dep/discourse-enunc`](/languages/pro/dep/discourse-enunc) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/discourse-enunc.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/discourse-enunc.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Occitan (<code>oc</code>)</strong> — 284 words</summary>

*Shortdef: enunciative particle* · [Open original page](/languages/oc/dep/discourse-enunc)

The Gascon varieties of Occitan has enunciative particles, which signal the modality of the sentence or clause. They are obligatory (although they can be elided in some phonetic contexts), they have a fixed position in the clause (before the main predicate, but after the subject if the subject is realized), and they can only be separated from the predicate by clitics. 

Most frequent ones include: 

- *que* (declarative, assertive)
- *ja* (declarative, assertive, underlines the certainty)
- *e* (interrogative)
- *be* (exclamative)

`discourse:enunc` is used to attach these particles to the predicate of the clause they belong to.



```conllu
**visual-style 7 6 discourse:enunc	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**

1	Un	_	DET	_	_	2	det	_	a
2	gojat	_	NOUN	_	_	7	nsubj	_	young-man
3	gran	_	ADJ	_	_	2	amod	_	tall
4	e	_	CCONJ	_	_	5	cc	_	and
5	espatlut	_	ADJ	_	_	3	conj	_	broad-shouldered
6	qu'	_	PART	_	_	7	discourse:enunc	_	PART
7	entrè	_	VERB	_	_	0	root	_	entered
8	.	_	PUNCT	_	_	7	punct	_	Gloss=.


1	A	_	_	_	_	0	_	_	_
2	tall	_	_	_	_	0	_	_	_
3	and	_	_	_	_	0	_	_	_
4	broad-shouldered	_	_	_	_	0	_	_	_
5	young	_	_	_	_	0	_	_	_
6	man	_	_	_	_	0	_	_	_
7	entered	_	_	_	_	0	_	_	_
8	.	_	_	_	_	0	_	_	_

```

</details>

<details open>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 187 words</summary>

*Shortdef: enunciative particle* · [Open original page](/languages/pro/dep/discourse-enunc)

Gascon varieties of Modern Occitan have enunciative particles which signal the modality of the sentence or clause. They are obligatory (although they can be elided in some phonetic contexts), they have a fixed position in the clause (before the main predicate, but after the subject if the subject is realized), and they can only be separated from the predicate by clitics. 
Most frequent ones include: 

- *que* (declarative, assertive)
- *ja* (declarative, assertive, underlines the certainty)
- *e* (interrogative)
- *be* (exclamative)

In Old Gascon, we see the emergence of the declarative particle *que*.
In the Old Gascon corpus **UD_Old_Occitan-CorAG** `discourse:enunc` is used to attach these particles to the predicate of the clause they belong to.

Some examples from **UD_Occitan-CorAG**:

```sdparse
e-l judgament que deu ester feit e complid ses tot tens ades \n and the judgment has to be made and completed without delay then
discourse:enunc(deu, que)
```

```sdparse
E que-ls dam per for que totz ans se cabien judges em-Banheres\n And we give them as a law that every year judges should change in Banières
discourse:enunc(dam, que)
```

</details>

</details>
