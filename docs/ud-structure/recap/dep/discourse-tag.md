# `discourse:tag` — Syntactic Relation Comparison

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

**Documented in 2/14 curated varieties**: [`fr`](/languages/fr/dep/discourse-tag), [`it`](/languages/it/dep/discourse-tag)

No dedicated `dep/discourse-tag.md` page in: `ca`, `es`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | tag questions | 105 | 2 | [`fr/dep/discourse-tag`](/languages/fr/dep/discourse-tag) |
| **Italian** | `it` | Tier 1 | tag | 279 | 2 | [`it/dep/discourse-tag`](/languages/it/dep/discourse-tag) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/discourse-tag.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/discourse-tag.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 99 words</summary>

*Shortdef: tag questions* · [Open original page](/languages/fr/dep/discourse-tag)

In French spoken treebanks, the `discourse:tag` subtype of the [`discourse`](https://universaldependencies.org/languages/fr/dep/discourse) relation is used for questions tags.
Most frequent questions tags are _…, hein ?_ or _…, non ?_


```sdparse
ah bah , je m' y attendais pas , hein ?  \n Well, I wasn't expecting that, was I?
discourse:tag(attendais,hein)
```

But more complex phrases can also be used as a question tag:

```sdparse
mais elle avait beaucoup peur de beaucoup de trucs, tu t'en souviens ? \n but she was really scared of a lot of things—do you remember that?
discourse:tag(avait,souviens)
```

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 270 words</summary>

*Shortdef: tag* · [Open original page](/languages/it/dep/discourse-tag)

The specialization is used in KIParlaForest for tag questions: short elements added at the end of a clause that ask the interlocutor for confirmation or agreement (*no*, *giusto*). The tag is attached to the head of the clause it refers to. It does not contribute to the syntax of the clause and does not have an answer function of its own, unlike a [`discourse`](https://universaldependencies.org/languages/it/dep/discourse) particle used as an answer.

```conllu
**text = perché eri piccolina e in famiglia no**
1	perché	perché	SCONJ	_	_	3	mark	_	_
2	eri	essere	AUX	_	_	3	cop	_	_
3	piccolina	piccolo	ADJ	_	_	0	root	_	_
4	e	e	CCONJ	_	_	3	discourse:filler	_	_
5	in	in	ADP	_	_	6	case	_	_
6	famiglia	famiglia	NOUN	_	_	3	obl	_	_
7	no	no	ADV	_	_	3	discourse:tag	_	_
```

```conllu
**text = poi dopo credo che sia chiuso anche quello adesso giusto**
1	poi	poi	ADV	_	_	3	cc	_	_
2	dopo	dopo	ADV	_	_	3	advmod	_	_
3	credo	credere	VERB	_	_	0	root	_	_
4	che	che	SCONJ	_	_	6	mark	_	_
5	sia	essere	AUX	_	_	6	aux	_	_
6	chiuso	chiudere	VERB	_	_	3	ccomp	_	_
7	anche	anche	ADV	_	_	8	advmod	_	_
8	quello	quello	PRON	_	_	6	nsubj	_	_
9	adesso	adesso	ADV	_	_	6	advmod	_	_
10	giusto	giusto	ADJ	_	_	6	discourse:tag	_	_
```

</details>

</details>
