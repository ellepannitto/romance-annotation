# `PART` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/PART.html)

## UD General Definition

**`PART`** — *particle* ([UD General ↗](https://universaldependencies.org/u/pos/PART.html))

> Particles are function words that must be associated with another word
> or phrase to impart meaning and that do not satisfy definitions of
> other universal parts of speech (e.g. [adpositions](ADP),
> [coordinating conjunctions](CCONJ), [subordinating conjunctions](SCONJ)
> or [auxiliary verbs](AUX)). Particles may encode grammatical
> categories such as negation. Particles are normally
> not inflected, although exceptions may occur.
>
> Note that the `PART` tag does not cover so-called _verbal particles_
> in Germanic languages, as in _give <b>in</b>_ or _end <b>up</b>_.
> These are adpositions or adverbs by origin and are tagged accordingly
> `ADP` or `ADV`.  Separable verb prefixes in German are treated
> analogically.
>
> Note that not all function words that are traditionally called
> particles in Japanese automatically qualify for the `PART` tag.  Some
> of them do, e.g. the question particle か / _ka._ Others (e.g. に /
> _ni,_ の / _no_) are parallel to adpositions in other languages and
> should thus be tagged `ADP`.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/11-pos-tags?id=q01-part-tag">01. PART tag usage &amp; lemma inventory</a> <em>(3.1 POS tags)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q06-negation-polarity">06. Negation (Polarity=Neg, PronType=Neg, advmod:neg, French ne)</a> <em>(2.2 Simple clauses)</em></li></ul></div>

**Documented in 4/14 curated varieties**: [`fr`](/languages/fr/pos/PART), [`it`](/languages/it/pos/PART), [`pt`](/languages/pt/pos/PART), [`lij`](/languages/lij/pos/PART)

No dedicated `pos/PART.md` page in: `ca`, `es`, `gl`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | particle | 38 | 0 | [`fr/pos/PART`](/languages/fr/pos/PART) |
| **Italian** | `it` | Tier 1 | particle | 69 | 0 | [`it/pos/PART`](/languages/it/pos/PART) |
| **Portuguese** | `pt` | Tier 1 | particle | 270 | 0 | [`pt/pos/PART`](/languages/pt/pos/PART) |
| **Ligurian** | `lij` | Tier 2 | particle | 112 | 1 | [`lij/pos/PART`](/languages/lij/pos/PART) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/PART.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/PART.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 32 words</summary>

*Shortdef: particle* · [Open original page](/languages/fr/pos/PART)

**Definition**

The `PART` tag is not used in most French Treebanks.

The two exceptions are:
 * `UD_French-ParTUT`: the negation particle _ne_.
 * `UD_French-FTB`: a few occurrences

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 63 words</summary>

*Shortdef: particle* · [Open original page](/languages/it/pos/PART)

The use of `PART` is limited to possessive markers, in English names: [en] ‘s: these do not occurr in Italian.

In some languages the tag includes negation particles (e.g. [en] _not;_ [de] _nicht;_ [tr] _mu_); in Italian however such instances (e.g. _non_) are tagged as a negation 
adverb. See [`ADV`](https://universaldependencies.org/it/pos/ADV).

**Examples**

* Wendy 's
* McDonald 's

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 265 words</summary>

*Shortdef: particle* · [Open original page](/languages/pt/pos/PART)

In Portuguese, `PART` is used to tag prefixes that form complex words, but not compounds.  In `ex-presidente, anti-capitalista, vice-diretor, pós-graduação`, the morphemes `ex-, anti-, vice-, pós-` should be tagged as `PART`. Note that when one uses one of those prefixes alone (in a sentence as `Minha pós não acaba nunca. (My post-grad never ends.)`) "pós" still stands for "pós-graduação". This is different from compound words, such as `norte-americano, meio-campo, porta-voz`, in which there is no particle and one cannot use only the prefix to recall the entire sense of the compound. Weekday names, such as `segunda-feira`, are analysed as compound words, even if the first part is used for the whole e.g. `Essa quarta, sem falta (This Wednesday, without failing.)`. Words such as `fim-de-semana, a partir de, de novo` are `MWE`s and their elements should not be tagged as `PART`.

This means that  prefixed words should be split in the tokenization step. Note that hyphenation is still a big issue here, since many of those complex words formed by particles would not necessarily  be split by a hyphen. Hyphenation is discussed in the new Regulation of Portuguese Orthography (2009) and some specific cases are explictly ruled: vice- and ex- always come with hyphen. But not all cases are specified and many dictionaries (and old corpora) carry both forms  `anti-capitalista` and `anticapitalista`.

`Part` is also used for negative particles, as `não, nem` in predicative contexts. Note that negative adverbs, as `nunca, jamais` are still tagged as `ADV`. 

Examples:

Negative particles: não, nem 

Prefixes: anti-, ex-, pós-, vice-, primeiro-, pró-, infra-

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 104 words</summary>

*Shortdef: particle* · [Open original page](/languages/lij/pos/PART)

**Definition**

The euphonic particle _l’_, which occurs before vowel-initial finite verb forms, is annotated as a separate `PART` token with lemma `l'` and no morphological features. It attaches to the head of its clause with [`dep`](https://universaldependencies.org/lij/dep/dep).

**Example**

In _l’arriva_, _l’_ and _arriva_ are separate syntactic words.

```conllu
1	a	o	DET	_	_	2	det	_	Gloss=the
2	figgiña	figgiña	NOUN	_	_	5	nsubj	_	Gloss=little-girl
3	a	o	PRON	_	_	5	expl	_	Gloss=she
4	l’	l'	PART	_	_	5	dep	_	SpaceAfter=No
5	arriva	arrivâ	VERB	_	_	0	root	_	Gloss=arrives

```

</details>

</details>
