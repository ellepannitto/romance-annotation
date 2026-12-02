# `discourse:filler` — Syntactic Relation Comparison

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

**Documented in 3/14 curated varieties**: [`es`](/languages/es/dep/discourse-filler), [`fr`](/languages/fr/dep/discourse-filler), [`it`](/languages/it/dep/discourse-filler)

No dedicated `dep/discourse-filler.md` page in: `ca`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | filler sound in spoken data | 90 | 1 | [`es/dep/discourse-filler`](/languages/es/dep/discourse-filler) |
| **French** | `fr` | Tier 1 | filler sound in spoken data | 80 | 2 | [`fr/dep/discourse-filler`](/languages/fr/dep/discourse-filler) |
| **Italian** | `it` | Tier 1 | filler | 177 | 2 | [`it/dep/discourse-filler`](/languages/it/dep/discourse-filler) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/discourse-filler.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/discourse-filler.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 88 words</summary>

*Shortdef: filler sound in spoken data* · [Open original page](/languages/es/dep/discourse-filler)

The `discourse:filler` subtype of the [`discourse`](https://universaldependencies.org/u/dep/discourse.html) relation is used in spoken data for sounds
that have no syntactic or semantic function (they correspond to a pause rather than a real word).
The filler is attached to the head of the phrase in which it occurs.

```sdparse
Yo le suelo decir a mi hermano : Joe , cuidao , eh . \n I him use-to say to my brother : Joe , careful , eh .
discourse:filler(cuidao, eh-13)
```

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 77 words</summary>

*Shortdef: filler sound in spoken data* · [Open original page](/languages/fr/dep/discourse-filler)

The `discourse:filler` subtype of the [`discourse`](https://universaldependencies.org/languages/fr/dep/discourse) relation is used in spoken data for speaker sounds acting as filled pauses to prolong planning time (they correspond to a pause rather than a real word).

```sdparse
alors, euh, c'est pas compliqué . \n then, um, it's not complicated 
discourse:filler(alors,euh)
```

```sdparse
je vais traverser, euh, le boulevard Gambetta . \n I'm going to cross, um, Gambetta Boulevard
discourse:filler(traverser,euh)
```

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 168 words</summary>

*Shortdef: filler* · [Open original page](/languages/it/dep/discourse-filler)

The specialization is used in KIParla, a corpus of spoken Italian, for fillers: filled pauses (*eh*, *ehm*) and function words (typically *e*) that fill a pause while the speaker plans the continuation and do not contribute to the syntax of the clause. The filler is attached to the word it precedes.

It differs from [`discourse`](https://universaldependencies.org/languages/it/dep/discourse), which covers discourse particles and markers with a pragmatic function (*allora*, *appunto*, *diciamo*), and from [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), which marks material that is repaired.

```conllu
**text = eh sì**
1	eh	eh	INTJ	_	_	2	discourse:filler	_	_
2	sì	sì	ADV	_	_	0	root	_	_
```

```conllu
**text = e no questo è suo**
1	e	e	CCONJ	_	_	2	discourse:filler	_	_
2	no	no	ADV	_	_	0	root	_	_
3	questo	questo	PRON	_	_	5	nsubj	_	_
4	è	essere	AUX	_	_	5	cop	_	_
5	suo	suo	DET	_	_	2	conj	_	_
```

</details>

</details>
